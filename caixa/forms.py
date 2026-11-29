from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Movement, ReserveContribution, UserProfile
from .services import AccountService


PROFILE_CHOICES = [
    ('', 'Selecione seu vínculo de trabalho'),
    *UserProfile.WorkProfile.choices,
]


class AccountLoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Login',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'autocomplete': 'username',
                'autofocus': True,
            }
        ),
    )


class SignUpForm(UserCreationForm):
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'autocomplete': 'email',
                'placeholder': 'voce@exemplo.com',
            }
        ),
    )
    full_name = forms.CharField(
        label='Nome',
        max_length=150,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'autocomplete': 'name',
                'placeholder': 'Digite seu nome',
            }
        ),
    )
    work_profile = forms.ChoiceField(
        label='Qual é o seu principal vínculo de trabalho atualmente?',
        choices=PROFILE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    monthly_income_range = forms.ChoiceField(
        label='Qual faixa de renda mensal pessoal melhor representa sua realidade?',
        required=False,
        choices=[
            ('', 'Selecione uma faixa (opcional)'),
            *UserProfile.MonthlyIncomeRange.choices,
        ],
        help_text=(
            'Opcional. Informe apenas uma faixa aproximada; não pedimos '
            'o valor exato.'
        ),
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    phone = forms.CharField(
        label='Telefone',
        required=False,
        max_length=30,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'autocomplete': 'tel',
                'placeholder': '(00) 00000-0000',
            }
        ),
    )
    gender = forms.ChoiceField(
        label='Gênero',
        required=False,
        choices=[('', 'Prefiro não informar'), *UserProfile.Gender.choices],
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    birth_date = forms.DateField(
        label='Data de nascimento',
        required=False,
        widget=forms.DateInput(
            attrs={'class': 'form-control', 'type': 'date', 'autocomplete': 'bday'},
        ),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username']
        labels = {'username': 'Login'}
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'username',
                    'placeholder': 'Escolha seu login',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            AccountService.create_account(
                user=user,
                full_name=self.cleaned_data['full_name'],
                work_profile=self.cleaned_data['work_profile'],
                monthly_income_range=self.cleaned_data['monthly_income_range'],
                phone=self.cleaned_data['phone'],
                gender=self.cleaned_data['gender'],
                birth_date=self.cleaned_data['birth_date'],
            )
        return user


class UserProfileForm(forms.ModelForm):
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(
            attrs={'class': 'form-control', 'autocomplete': 'email'},
        ),
    )

    class Meta:
        model = UserProfile
        fields = [
            'full_name',
            'email',
            'phone',
            'gender',
            'birth_date',
            'work_profile',
            'monthly_income_range',
        ]
        labels = {
            'full_name': 'Nome completo',
            'phone': 'Telefone',
            'gender': 'Gênero',
            'birth_date': 'Data de nascimento',
            'work_profile': 'Qual é o seu principal vínculo de trabalho atualmente?',
            'monthly_income_range': (
                'Qual faixa de renda mensal pessoal melhor representa sua realidade?'
            ),
        }
        widgets = {
            'full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'name',
                }
            ),
            'work_profile': forms.Select(
                attrs={'class': 'form-control'},
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'tel',
                    'placeholder': '(00) 00000-0000',
                }
            ),
            'gender': forms.Select(
                attrs={'class': 'form-control'},
            ),
            'birth_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'autocomplete': 'bday',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['work_profile'].choices = PROFILE_CHOICES
        self.fields['gender'].choices = [
            ('', 'Prefiro não informar'),
            *UserProfile.Gender.choices,
        ]
        if self.instance and self.instance.pk:
            self.fields['email'].initial = self.instance.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.user.email = self.cleaned_data['email']
        if commit:
            profile.save()
            profile.user.save(update_fields=['email'])
        return profile


class MovementForm(forms.ModelForm):
    class Meta:
        model = Movement
        fields = ['kind', 'description', 'amount']
        widgets = {
            'kind': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ex.: entrega, combustível, almoço',
                    'autocomplete': 'off',
                }
            ),
            'amount': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '0,00',
                    'min': '0.01',
                    'step': '0.01',
                    'inputmode': 'decimal',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['kind'].choices = [
            ('', 'Selecione'),
            *Movement.Kind.choices,
        ]


class ReserveContributionForm(forms.ModelForm):
    class Meta:
        model = ReserveContribution
        fields = ['amount']
        widgets = {
            'amount': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '0,00',
                    'min': '0.01',
                    'step': '0.01',
                    'inputmode': 'decimal',
                }
            ),
        }


class RetirementIncomeForm(forms.Form):
    monthly_income = forms.DecimalField(
        label='Quanto você gostaria de receber por mês? (R$)',
        min_value=0.01,
        max_value=999999999.99,
        max_digits=11,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: 2.000,00',
                'min': '0.01',
                'step': '0.01',
                'inputmode': 'decimal',
            }
        ),
        help_text=(
            'Vamos comparar esse objetivo com taxas e proventos observados '
            'nos dados de mercado disponíveis.'
        ),
    )
