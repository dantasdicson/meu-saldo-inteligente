from decimal import Decimal

from django.core.validators import MinValueValidator
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class UserProfile(models.Model):
    class Gender(models.TextChoices):
        WOMAN = 'woman', _('Mulher')
        MAN = 'man', _('Homem')
        NON_BINARY = 'non_binary', _('Não binário')
        OTHER = 'other', _('Outra identidade')
        PREFER_NOT_TO_SAY = 'prefer_not_to_say', _('Prefiro não informar')

    class WorkProfile(models.TextChoices):
        APP_DRIVER = 'app_driver', 'Motorista de aplicativo'
        SELF_EMPLOYED = 'self_employed', 'Trabalhador(a) autônomo(a)'
        EMPLOYEE = 'employee', 'Trabalhador(a) CLT (carteira assinada)'
        PERSONAL = 'personal', 'Estudante ou organização pessoal'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='financial_profile',
    )
    full_name = models.CharField('nome completo', max_length=150, blank=True)
    phone = models.CharField('telefone', max_length=30, blank=True)
    gender = models.CharField(
        'gênero',
        max_length=20,
        choices=Gender.choices,
        blank=True,
    )
    birth_date = models.DateField('data de nascimento', null=True, blank=True)
    onboarding_completed = models.BooleanField(
        'apresentação inicial concluída',
        default=False,
    )
    work_profile = models.CharField(
        'perfil de uso',
        max_length=20,
        choices=WorkProfile.choices,
    )

    class Meta:
        verbose_name = 'perfil financeiro'
        verbose_name_plural = 'perfis financeiros'

    def __str__(self):
        return f'{self.full_name or self.user.username}: {self.get_work_profile_display()}'


class Movement(models.Model):
    class Kind(models.TextChoices):
        INCOME = 'income', 'Entrada'
        EXPENSE = 'expense', 'Saída'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='cash_movements',
        null=True,
        blank=True,
    )
    kind = models.CharField('tipo', max_length=10, choices=Kind.choices)
    description = models.CharField('descrição', max_length=100)
    amount = models.DecimalField(
        'valor',
        max_digits=10,
        decimal_places=2,
        validators=[
            MinValueValidator(
                Decimal('0.01'),
                message='Informe um valor maior que zero.',
            )
        ],
    )
    date = models.DateField('data', default=timezone.localdate)
    created_at = models.DateTimeField('registrado em', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'lançamento'
        verbose_name_plural = 'lançamentos'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gt=0),
                name='movement_amount_positive',
            ),
        ]

    def __str__(self):
        return f'{self.get_kind_display()}: {self.description} (R$ {self.amount})'


class ReserveContribution(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reserve_contributions',
        null=True,
        blank=True,
    )
    amount = models.DecimalField(
        'valor separado',
        max_digits=10,
        decimal_places=2,
        validators=[
            MinValueValidator(
                Decimal('0.01'),
                message='Informe um valor maior que zero.',
            )
        ],
    )
    date = models.DateField('data', default=timezone.localdate)
    created_at = models.DateTimeField('registrado em', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'reserva de manutenção'
        verbose_name_plural = 'reservas de manutenção'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gt=0),
                name='reserve_contribution_amount_positive',
            ),
        ]

    def __str__(self):
        return f'Reserva de manutenção (R$ {self.amount})'
