from decimal import Decimal

from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Q, Sum

from .models import Movement, ReserveContribution, UserProfile


class AccountService:
    @staticmethod
    @transaction.atomic
    def create_account(
        *,
        user,
        full_name,
        work_profile,
        monthly_income_range='',
        phone='',
        gender='',
        birth_date=None,
    ):
        user.save()
        UserProfile.objects.create(
            user=user,
            full_name=full_name,
            work_profile=work_profile,
            monthly_income_range=monthly_income_range,
            phone=phone,
            gender=gender,
            birth_date=birth_date,
        )
        return user


class FinanceService:
    @staticmethod
    def record_movement(*, user: User, movement: Movement):
        movement.user = user
        movement.save()
        return movement

    @staticmethod
    def record_reserve_contribution(
        *,
        user: User,
        contribution: ReserveContribution,
    ):
        contribution.user = user
        contribution.save()
        return contribution

    @staticmethod
    def dashboard_data(*, user: User, today):
        movements = Movement.objects.filter(user=user, date=today)
        totals = movements.aggregate(
            income=Sum('amount', filter=Q(kind=Movement.Kind.INCOME)),
            expenses=Sum('amount', filter=Q(kind=Movement.Kind.EXPENSE)),
        )
        income = totals['income'] or Decimal('0.00')
        expenses = totals['expenses'] or Decimal('0.00')
        reserves = ReserveContribution.objects.filter(user=user)
        reserve_today = reserves.filter(date=today).aggregate(
            total=Sum('amount')
        )['total'] or Decimal('0.00')
        reserve_total = reserves.aggregate(
            total=Sum('amount')
        )['total'] or Decimal('0.00')

        return {
            'movements': movements,
            'income': income,
            'expenses': expenses,
            'net': income - expenses,
            'reserve_today': reserve_today,
            'reserve_total': reserve_total,
        }

    @staticmethod
    def profile_settings(profile):
        if profile is None:
            return {
                'description_placeholder': 'Ex.: renda, mercado, transporte',
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe os valores que você está formando para lidar '
                    'com imprevistos sem comprometer despesas essenciais.'
                ),
            }

        settings = {
            UserProfile.WorkProfile.APP_DRIVER: {
                'description_placeholder': (
                    'Ex.: corrida, combustível, pedágio'
                ),
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe o valor que está formando para imprevistos, '
                    'como um reparo urgente no veículo. Manutenção prevista '
                    'pode ficar em um objetivo separado.'
                ),
            },
            UserProfile.WorkProfile.SELF_EMPLOYED: {
                'description_placeholder': (
                    'Ex.: serviço, material, transporte'
                ),
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe o valor que está formando para imprevistos '
                    'essenciais pessoais ou do trabalho.'
                ),
            },
            UserProfile.WorkProfile.EMPLOYEE: {
                'description_placeholder': (
                    'Ex.: salário, transporte, alimentação'
                ),
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe os valores que você está formando para lidar '
                    'com imprevistos sem comprometer despesas essenciais.'
                ),
            },
            UserProfile.WorkProfile.UNEMPLOYED: {
                'description_placeholder': (
                    'Ex.: renda eventual, contas, alimentação'
                ),
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe os valores que você está formando para lidar '
                    'com imprevistos sem comprometer despesas essenciais.'
                ),
            },
            UserProfile.WorkProfile.PERSONAL: {
                'description_placeholder': (
                    'Ex.: renda, mercado, transporte'
                ),
                'reserve_title': 'Reserva de emergência',
                'reserve_description': (
                    'Acompanhe os valores que você está formando para lidar '
                    'com imprevistos sem comprometer despesas essenciais.'
                ),
            },
        }
        return settings[profile.work_profile]
