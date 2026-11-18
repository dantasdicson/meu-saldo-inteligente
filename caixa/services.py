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
        phone='',
        gender='',
        birth_date=None,
    ):
        user.save()
        UserProfile.objects.create(
            user=user,
            full_name=full_name,
            work_profile=work_profile,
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
                'reserve_title': 'Caixinha de objetivos',
                'reserve_description': (
                    'Separe um valor para seus planos ou imprevistos. '
                    'Você escolhe quanto guardar.'
                ),
            }

        settings = {
            UserProfile.WorkProfile.APP_DRIVER: {
                'description_placeholder': (
                    'Ex.: corrida, combustível, pedágio'
                ),
                'reserve_title': 'Caixinha de manutenção',
                'reserve_description': (
                    'Separe um valor para cuidar do veículo: óleo, pneus '
                    'e imprevistos.'
                ),
            },
            UserProfile.WorkProfile.SELF_EMPLOYED: {
                'description_placeholder': (
                    'Ex.: serviço, material, transporte'
                ),
                'reserve_title': 'Reserva para sua atividade',
                'reserve_description': (
                    'Separe um valor para materiais, ferramentas e '
                    'imprevistos do trabalho.'
                ),
            },
            UserProfile.WorkProfile.EMPLOYEE: {
                'description_placeholder': (
                    'Ex.: salário, transporte, alimentação'
                ),
                'reserve_title': 'Caixinha para imprevistos',
                'reserve_description': (
                    'Separe um valor para despesas inesperadas. '
                    'Você escolhe quanto guardar.'
                ),
            },
            UserProfile.WorkProfile.PERSONAL: {
                'description_placeholder': (
                    'Ex.: renda, mercado, transporte'
                ),
                'reserve_title': 'Caixinha de objetivos',
                'reserve_description': (
                    'Separe um valor para seus planos ou imprevistos. '
                    'Você escolhe quanto guardar.'
                ),
            },
        }
        return settings[profile.work_profile]
