from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from .market_data import get_market_summary, get_retirement_comparisons
from .services import FinanceService
from .trilhas import BOOK_RECOMMENDATIONS, TRILHAS
from .forms import (
    MovementForm,
    RetirementIncomeForm,
    ReserveContributionForm,
    SignUpForm,
    UserProfileForm,
)
from .glossary import MARKET_TERMS
from .models import Movement, ReserveContribution, UserProfile


def register(request):
    if request.user.is_authenticated:
        return redirect('caixa:dashboard')

    form = SignUpForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Conta criada. Seu perfil já está configurado.')
        return redirect('caixa:dashboard')

    return render(request, 'registration/register.html', {'form': form})


@login_required
def edit_profile(request):
    profile, _ = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'work_profile': UserProfile.WorkProfile.PERSONAL,
        },
    )
    form = UserProfileForm(request.POST or None, instance=profile)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Seu perfil foi atualizado.')
        return redirect('caixa:dashboard')

    return render(request, 'registration/profile.html', {'form': form})


@login_required
def complete_onboarding(request):
    if request.method != 'POST':
        return redirect('caixa:dashboard')

    profile, _ = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'work_profile': UserProfile.WorkProfile.PERSONAL},
    )
    profile.onboarding_completed = True
    profile.save(update_fields=['onboarding_completed'])

    if request.POST.get('action') == 'start_trail':
        request.session['learning_trail_step'] = 0
        return redirect('caixa:trilhas')
    return redirect('caixa:dashboard')


@login_required
def complete_reserve_intro(request):
    if request.method != 'POST':
        return redirect('caixa:dashboard')

    profile, _ = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'work_profile': UserProfile.WorkProfile.PERSONAL},
    )
    profile.emergency_reserve_intro_completed = True
    profile.save(update_fields=['emergency_reserve_intro_completed'])
    return redirect(f'{reverse("caixa:dashboard")}#caixinha')


@login_required
def learning_trails(request):
    lessons = [
        {'trail': trail, 'lesson': lesson}
        for trail in TRILHAS
        for lesson in trail['lessons']
    ]
    progress_key = 'learning_trail_step'

    if request.method == 'POST':
        action = request.POST.get('action')
        current_step = request.session.get(progress_key)

        if action == 'start':
            request.session[progress_key] = 0
        elif action == 'next' and current_step is not None:
            request.session[progress_key] = min(
                current_step + 1,
                len(lessons),
            )
        elif action == 'previous' and current_step is not None:
            request.session[progress_key] = max(current_step - 1, 0)
        elif action == 'restart':
            request.session[progress_key] = 0
        else:
            return redirect('caixa:trilhas')

        return redirect('caixa:trilhas')

    current_step = request.session.get(progress_key)
    if current_step is not None:
        current_step = min(max(current_step, 0), len(lessons))

    return render(
        request,
        'caixa/trilhas.html',
        {
            'started': current_step is not None,
            'completed': current_step == len(lessons),
            'book_recommendations': BOOK_RECOMMENDATIONS,
            'current_step': current_step,
            'total_steps': len(lessons),
            'lesson_item': (
                lessons[current_step]
                if current_step is not None and current_step < len(lessons)
                else None
            ),
            'progress_percent': (
                round(current_step / len(lessons) * 100)
                if current_step is not None
                else 0
            ),
        },
    )


def market_glossary(request):
    query = request.GET.get('q', '').strip()[:80]
    normalized_query = query.casefold()
    terms = [
        term for term in MARKET_TERMS
        if not normalized_query
        or normalized_query in ' '.join((
            term['term'],
            term['acronym'],
            term['category'],
            term['short'],
            term['explanation'],
            term['example'],
            term['search_terms'],
        )).casefold()
    ]
    return render(
        request,
        'caixa/market_glossary.html',
        {'terms': terms, 'query': query},
    )


@login_required
def retirement_income_calculator(request):
    form = RetirementIncomeForm(request.POST or None)
    monthly_income = None
    comparisons = []
    comparison_errors = []

    if request.method == 'POST' and form.is_valid():
        monthly_income = form.cleaned_data['monthly_income']
        comparison_data = get_retirement_comparisons(monthly_income)
        comparisons = comparison_data['comparisons']
        comparison_errors = comparison_data['errors']

    return render(
        request,
        'caixa/retirement_calculator.html',
        {
            'form': form,
            'monthly_income': monthly_income,
            'comparisons': comparisons,
            'comparison_errors': comparison_errors,
        },
    )


@login_required
def market_summary(request):
    summary = get_market_summary()
    if not summary['items']:
        return JsonResponse(summary, status=503)
    return JsonResponse(summary)


@login_required
def dashboard(request):
    today = timezone.localdate()
    try:
        profile = request.user.financial_profile
    except UserProfile.DoesNotExist:
        profile = None

    form = MovementForm()
    reserve_form = ReserveContributionForm()
    reserve_form.auto_id = 'id_reserve_%s'

    if request.method == 'POST':
        if request.POST.get('action') == 'reserve':
            reserve_form = ReserveContributionForm(request.POST)
            reserve_form.auto_id = 'id_reserve_%s'
            if reserve_form.is_valid():
                contribution = reserve_form.save(commit=False)
                FinanceService.record_reserve_contribution(
                    user=request.user,
                    contribution=contribution,
                )
                messages.success(
                    request,
                    'Valor registrado na sua caixinha.',
                )
                return redirect('caixa:dashboard')
        else:
            form = MovementForm(request.POST)
            if form.is_valid():
                movement = form.save(commit=False)
                FinanceService.record_movement(
                    user=request.user,
                    movement=movement,
                )
                messages.success(request, 'Lançamento registrado com sucesso.')
                return redirect('caixa:dashboard')

    is_app_driver = (
        profile is not None
        and profile.work_profile == UserProfile.WorkProfile.APP_DRIVER
    )
    profile_settings = FinanceService.profile_settings(profile)
    form.fields['description'].widget.attrs['placeholder'] = (
        profile_settings['description_placeholder']
    )
    dashboard_data = FinanceService.dashboard_data(
        user=request.user,
        today=today,
    )
    market_data = get_market_summary()

    return render(
        request,
        'caixa/dashboard.html',
        {
            'form': form,
            'reserve_form': reserve_form,
            **dashboard_data,
            'profile': profile,
            'show_onboarding': (
                profile is not None and not profile.onboarding_completed
            ),
            'reserve_intro_completed': (
                profile is not None
                and profile.emergency_reserve_intro_completed
            ),
            'is_app_driver': is_app_driver,
            **profile_settings,
            'today': today,
            'market_data': market_data,
        },
    )
