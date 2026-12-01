import os
from datetime import date, timedelta
from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from . import market_data
from .models import Movement, ReserveContribution, UserProfile


class AccountTests(TestCase):
    def test_application_pages_use_the_shared_header(self):
        user = User.objects.create_user(
            username='cabecalho',
            password='SenhaSegura2026!',
        )
        UserProfile.objects.create(
            user=user,
            full_name='Pessoa do Cabeçalho',
            work_profile=UserProfile.WorkProfile.PERSONAL,
        )
        self.client.force_login(user)
        market_summary = {
            'configured': True,
            'items': [{
                'symbol': 'PETR4',
                'label': 'PETR4',
                'name': 'Petrobras',
                'value': 35.5,
                'change': 1.2,
                'updated_at': '16/11 10:00',
                'series': '',
                'currency': False,
                'decimals': 2,
            }],
            'missing': [],
            'error': '',
        }

        with patch(
            'caixa.context_processors.get_market_summary',
            return_value=market_summary,
        ):
            for url_name in (
                'caixa:dashboard',
                'caixa:edit_profile',
                'caixa:retirement_calculator',
                'caixa:trilhas',
                'caixa:market_glossary',
            ):
                with self.subTest(page=url_name):
                    response = self.client.get(reverse(url_name))
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, 'dashboard-topbar')
                    self.assertContains(response, 'site-navigation')
                    self.assertContains(response, '>Início</a>')
                    self.assertContains(response, '>Minha trilha</a>')
                    self.assertContains(response, '>Simular aposentadoria</a>')
                    self.assertContains(response, 'Glossário')
                    self.assertContains(response, 'Pessoa do Cabeçalho')
                    self.assertContains(response, 'data-market-symbol="PETR4"')

    def test_public_pages_use_shared_header_with_login_link(self):
        with patch(
            'caixa.context_processors.get_market_summary',
            return_value={
                'configured': False,
                'items': [],
                'missing': [],
                'error': '',
            },
        ):
            for url_name in ('login', 'caixa:register'):
                with self.subTest(page=url_name):
                    response = self.client.get(reverse(url_name))
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, 'dashboard-topbar')
                    self.assertContains(response, 'site-navigation')
                    self.assertContains(response, '>Início</a>')
                    self.assertNotContains(response, '>Minha trilha</a>')
                    self.assertContains(response, '>Simular aposentadoria</a>')
                    self.assertContains(response, '>Entrar</a>')
                    self.assertNotContains(
                        response,
                        f'href="{reverse("caixa:trilhas")}"',
                    )

    def test_registration_creates_account_and_selected_profile(self):
        response = self.client.post(
            reverse('caixa:register'),
            {
                'username': 'motorista',
                'full_name': 'Ana Motorista',
                'email': 'ana@example.com',
                'work_profile': UserProfile.WorkProfile.APP_DRIVER,
                'monthly_income_range': (
                    UserProfile.MonthlyIncomeRange.FROM_3001_TO_5000
                ),
                'phone': '(11) 99999-1234',
                'gender': UserProfile.Gender.WOMAN,
                'birth_date': '1995-04-12',
                'password1': 'RotaSegura2026!',
                'password2': 'RotaSegura2026!',
            },
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        user = User.objects.get(username='motorista')
        self.assertTrue(user.check_password('RotaSegura2026!'))
        self.assertEqual(user.financial_profile.full_name, 'Ana Motorista')
        self.assertEqual(user.email, 'ana@example.com')
        self.assertEqual(user.financial_profile.phone, '(11) 99999-1234')
        self.assertEqual(
            user.financial_profile.monthly_income_range,
            UserProfile.MonthlyIncomeRange.FROM_3001_TO_5000,
        )
        self.assertEqual(user.financial_profile.gender, UserProfile.Gender.WOMAN)
        self.assertEqual(
            user.financial_profile.birth_date.isoformat(),
            '1995-04-12',
        )
        self.assertEqual(
            user.financial_profile.work_profile,
            UserProfile.WorkProfile.APP_DRIVER,
        )
        self.assertFalse(user.financial_profile.onboarding_completed)
        self.assertFalse(user.financial_profile.emergency_reserve_intro_completed)
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_registration_accepts_unemployed_work_profile(self):
        response = self.client.post(
            reverse('caixa:register'),
            {
                'username': 'desempregado',
                'full_name': 'Pessoa Desempregada',
                'email': 'pessoa@example.com',
                'work_profile': UserProfile.WorkProfile.UNEMPLOYED,
                'password1': 'RotaSegura2026!',
                'password2': 'RotaSegura2026!',
            },
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        user = User.objects.get(username='desempregado')
        self.assertEqual(
            user.financial_profile.work_profile,
            UserProfile.WorkProfile.UNEMPLOYED,
        )
        self.assertContains(
            self.client.get(reverse('caixa:dashboard')),
            'renda eventual, contas, alimentação',
        )

    def test_registration_requires_an_explicit_profile_choice(self):
        response = self.client.post(
            reverse('caixa:register'),
            {
                'username': 'sem_perfil',
                'full_name': 'Pessoa Sem Perfil',
                'email': 'pessoa@example.com',
                'password1': 'RotaSegura2026!',
                'password2': 'RotaSegura2026!',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='sem_perfil').exists())
        self.assertContains(
            response,
            'Qual é o seu principal vínculo de trabalho atualmente?',
        )
        self.assertContains(response, 'Selecione seu vínculo de trabalho')

    def test_registration_requires_full_name(self):
        response = self.client.post(
            reverse('caixa:register'),
            {
                'username': 'sem_nome',
                'email': 'pessoa@example.com',
                'work_profile': UserProfile.WorkProfile.PERSONAL,
                'password1': 'RotaSegura2026!',
                'password2': 'RotaSegura2026!',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='sem_nome').exists())
        self.assertContains(response, 'Este campo é obrigatório.')

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('caixa:dashboard'))

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("caixa:dashboard")}',
        )

    def test_dashboard_guides_first_time_user_into_learning_trail(self):
        user = User.objects.create_user(
            username='primeiro_acesso',
            password='SenhaSegura2026!',
        )
        profile = UserProfile.objects.create(
            user=user,
            work_profile=UserProfile.WorkProfile.PERSONAL,
        )
        self.client.force_login(user)

        dashboard = self.client.get(reverse('caixa:dashboard'))
        self.assertContains(dashboard, 'Organize sua vida financeira')
        self.assertContains(
            dashboard,
            'Registre entradas e saídas do dia para ver a diferença entre elas',
        )
        self.assertContains(dashboard, 'Acompanhe sua reserva à parte')
        self.assertContains(dashboard, 'Aprenda no seu ritmo')
        self.assertContains(dashboard, 'sugestões de livros')

        response = self.client.post(
            reverse('caixa:complete_onboarding'),
            {'action': 'start_trail'},
        )
        self.assertRedirects(response, reverse('caixa:trilhas'))
        profile.refresh_from_db()
        self.assertTrue(profile.onboarding_completed)
        self.assertEqual(self.client.session['learning_trail_step'], 0)
        self.assertContains(
            self.client.get(reverse('caixa:trilhas')),
            'Inflação no dia a dia',
        )

        dashboard = self.client.get(reverse('caixa:dashboard'))
        self.assertNotContains(dashboard, 'Organize sua vida financeira')

    def test_user_can_dismiss_onboarding_and_keep_using_dashboard(self):
        user = User.objects.create_user(
            username='pular_apresentacao',
            password='SenhaSegura2026!',
        )
        profile = UserProfile.objects.create(
            user=user,
            work_profile=UserProfile.WorkProfile.PERSONAL,
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse('caixa:complete_onboarding'),
            {'action': 'skip'},
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        profile.refresh_from_db()
        self.assertTrue(profile.onboarding_completed)
        self.assertNotContains(
            self.client.get(reverse('caixa:dashboard')),
            'Organize sua vida financeira',
        )

    def test_reserve_intro_explains_emergency_fund_and_can_be_completed(self):
        user = User.objects.create_user(
            username='reserva_intro',
            password='SenhaSegura2026!',
        )
        profile = UserProfile.objects.create(
            user=user,
            work_profile=UserProfile.WorkProfile.PERSONAL,
        )
        self.client.force_login(user)

        dashboard = self.client.get(reverse('caixa:dashboard'))
        self.assertContains(dashboard, 'Reserva de emergência')
        self.assertContains(dashboard, 'Conheça sua reserva de emergência')
        self.assertContains(dashboard, 'id="reserve-intro-dialog"')
        self.assertContains(dashboard, 'Para que serve?')
        self.assertContains(dashboard, 'Comece pelas despesas essenciais')
        self.assertContains(dashboard, 'R$ 2.000 × 6 = R$ 12.000')
        self.assertContains(dashboard, 'seis meses das despesas essenciais')
        self.assertContains(dashboard, 'Etapa 4 de 4')
        self.assertContains(dashboard, 'Portal do Investidor (CVM)')
        self.assertContains(dashboard, 'Priorize acesso e cuidado')
        self.assertContains(dashboard, 'mas não movimenta dinheiro de verdade')

        response = self.client.post(
            reverse('caixa:complete_reserve_intro'),
        )

        self.assertRedirects(
            response,
            f'{reverse("caixa:dashboard")}#caixinha',
        )
        profile.refresh_from_db()
        self.assertTrue(profile.emergency_reserve_intro_completed)
        dashboard = self.client.get(reverse('caixa:dashboard'))
        self.assertContains(dashboard, 'Rever como funciona')

    def test_reserve_intro_completion_requires_login(self):
        response = self.client.post(
            reverse('caixa:complete_reserve_intro'),
        )

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("caixa:complete_reserve_intro")}',
        )

    def test_user_can_update_their_profile(self):
        user = User.objects.create_user(
            username='pessoa',
            password='SenhaSegura2026!',
        )
        UserProfile.objects.create(
            user=user,
            work_profile=UserProfile.WorkProfile.APP_DRIVER,
        )
        self.client.force_login(user)

        response = self.client.post(
            reverse('caixa:edit_profile'),
            {
                'full_name': 'Pessoa Participante',
                'email': 'participante@example.com',
                'phone': '11999990000',
                'gender': UserProfile.Gender.PREFER_NOT_TO_SAY,
                'birth_date': '2000-01-02',
                'work_profile': UserProfile.WorkProfile.PERSONAL,
                'monthly_income_range': (
                    UserProfile.MonthlyIncomeRange.FROM_5001_TO_10000
                ),
            },
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        user.financial_profile.refresh_from_db()
        user.refresh_from_db()
        self.assertEqual(
            user.financial_profile.work_profile,
            UserProfile.WorkProfile.PERSONAL,
        )
        self.assertEqual(
            user.financial_profile.monthly_income_range,
            UserProfile.MonthlyIncomeRange.FROM_5001_TO_10000,
        )
        self.assertEqual(user.financial_profile.full_name, 'Pessoa Participante')
        self.assertEqual(user.email, 'participante@example.com')
        self.assertEqual(user.financial_profile.phone, '11999990000')
        self.assertEqual(
            user.financial_profile.gender,
            UserProfile.Gender.PREFER_NOT_TO_SAY,
        )
        self.assertEqual(
            user.financial_profile.birth_date.isoformat(),
            '2000-01-02',
        )

    def test_profile_page_displays_username_used_for_login(self):
        user = User.objects.create_user(
            username='dicson.dantas',
            password='SenhaSegura2026!',
        )
        UserProfile.objects.create(
            user=user,
            full_name='Dicson Dantas Junior',
            work_profile=UserProfile.WorkProfile.PERSONAL,
        )
        self.client.force_login(user)

        response = self.client.get(reverse('caixa:edit_profile'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'LOGIN')
        self.assertContains(response, 'dicson.dantas')
        self.assertContains(response, 'Use este login junto com sua senha para entrar.')


class LearningTrailTests(TestCase):
    def test_trails_require_login(self):
        response = self.client.get(reverse('caixa:trilhas'))

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("caixa:trilhas")}',
        )

    def test_user_discovers_one_lesson_at_a_time_and_can_finish_journey(self):
        user = User.objects.create_user(
            username='aluno',
            password='SenhaSegura2026!',
        )
        self.client.force_login(user)
        response = self.client.post(
            reverse('caixa:trilhas'),
            {'action': 'start'},
        )
        self.assertRedirects(response, reverse('caixa:trilhas'))

        first_lesson = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(first_lesson, 'Inflação no dia a dia')
        self.assertNotContains(first_lesson, 'Sugestões de livros')
        self.assertContains(first_lesson, 'O que o IPCA mede?')
        self.assertContains(first_lesson, 'A Selic não mede a inflação.')
        self.assertContains(first_lesson, 'IBGE: inflação e IPCA')
        self.assertContains(first_lesson, 'Banco Central: taxa Selic')
        self.assertContains(first_lesson, '/static/images/lessons/inflation.svg')
        self.assertContains(first_lesson, 'alt="Ilustração de preços e poder de compra"')
        self.assertNotContains(first_lesson, 'Conheça seus gastos essenciais')
        self.assertNotContains(first_lesson, 'Bitcoin e criptoativos')

        self.client.post(reverse('caixa:trilhas'), {'action': 'next'})
        second_lesson = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(second_lesson, 'O que seu dinheiro consegue comprar?')
        self.assertContains(second_lesson, 'R$ 100 que passam a R$ 105')
        self.assertContains(second_lesson, 'O ganho real fica perto de 1%')
        self.assertNotContains(second_lesson, 'Conheça seus gastos essenciais')

        self.client.post(reverse('caixa:trilhas'), {'action': 'next'})
        third_lesson = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(third_lesson, 'Organize o orçamento por prioridades')
        self.assertContains(third_lesson, 'Definir prioridades ajuda')
        self.assertContains(third_lesson, 'marque suas prioridades')
        self.assertNotContains(third_lesson, 'Bitcoin e criptoativos')

        for _ in range(4):
            self.client.post(reverse('caixa:trilhas'), {'action': 'next'})

        compound_interest_lesson = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(
            compound_interest_lesson,
            'Juros compostos: juros sobre juros',
        )
        self.assertContains(
            compound_interest_lesson,
            'No segundo, os 10% são calculados sobre R$ 110',
        )
        self.assertContains(compound_interest_lesson, 'M = C × (1 + i)^t')
        self.assertContains(
            compound_interest_lesson,
            'Custo Efetivo Total',
        )
        self.assertContains(
            compound_interest_lesson,
            'Banco Central: Calculadora do Cidadão',
        )
        self.assertContains(compound_interest_lesson, 'LIÇÃO 7 DE 12')

        for _ in range(5):
            self.client.post(reverse('caixa:trilhas'), {'action': 'next'})

        final_lesson = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(final_lesson, 'Bitcoin e criptoativos')
        self.assertContains(final_lesson, 'Não têm rendimento garantido')
        self.assertContains(final_lesson, 'desconfie de promessa de lucro certo')

        self.client.post(reverse('caixa:trilhas'), {'action': 'next'})
        completion = self.client.get(reverse('caixa:trilhas'))
        self.assertContains(completion, 'FIM DAS LIÇÕES')
        self.assertContains(completion, 'Sugestões de livros')
        self.assertContains(completion, 'A Psicologia Financeira')
        self.assertContains(completion, 'Morgan Housel')
        self.assertContains(completion, 'Os Segredos da Mente Milionária')
        self.assertContains(completion, 'T. Harv Eker')
        self.assertContains(completion, 'não garante riqueza')
        self.assertContains(completion, 'Pai Rico, Pai Pobre')
        self.assertContains(completion, 'Robert T. Kiyosaki')
        self.assertContains(completion, 'Do Mil ao Milhão: Sem Cortar o Cafezinho!')
        self.assertContains(completion, 'Thiago Nigro (Primo Rico)')
        self.assertContains(completion, 'O Investidor Inteligente')
        self.assertContains(completion, 'Benjamin Graham')
        self.assertContains(completion, 'O Investidor em Ações de Dividendos')
        self.assertContains(completion, 'Ilustração temática')
        self.assertContains(completion, 'O Rei dos Dividendos')
        self.assertContains(completion, 'Luiz Barsi Filho')
        self.assertContains(
            completion,
            'src="/static/images/books/rei-dos-dividendos-cover.png"',
        )
        self.assertContains(completion, 'alt="Capa de O Rei dos Dividendos"')
        self.assertContains(
            completion,
            'src="/static/images/books/mente-milionaria-cover.png"',
        )
        self.assertContains(
            completion,
            'alt="Capa de Os Segredos da Mente Milionária"',
        )
        self.assertContains(
            completion,
            'relato e uma perspectiva pessoal',
        )
        self.assertContains(
            completion,
            'https://www.amazon.com.br/s?k=Os+Segredos+da+Mente+Milionaria+ebook',
        )
        self.assertContains(
            completion,
            'https://www.amazon.com.br/s?k=Pai+Rico+Pai+Pobre+ebook',
        )
        self.assertContains(
            completion,
            'https://www.amazon.com.br/s?k=Do+Mil+ao+Milhao+Thiago+Nigro+ebook',
        )
        self.assertContains(
            completion,
            'https://www.amazon.com.br/s?k=O+Investidor+Inteligente+Benjamin+Graham+ebook',
        )
        self.assertContains(
            completion,
            'https://www.amazon.com.br/s?k=O+Rei+dos+Dividendos+Luiz+Barsi+ebook',
        )


class MarketGlossaryTests(TestCase):
    def test_glossary_explains_requested_market_terms(self):
        response = self.client.get(reverse('caixa:market_glossary'))

        self.assertEqual(response.status_code, 200)
        for term in (
            'Yield', 'DY', 'ROI', 'USD', 'USDT', 'CDB', 'LCI / LCA',
            'CRI / CRA', 'ON / PN', 'ETF', 'Selic', 'CDI', 'IPCA',
            'Ibovespa (IBOV)', 'B3', 'CVM', 'Bacen / BC', 'Copom', 'FGC',
            'Índice futuro', 'Contrato futuro',
        ):
            with self.subTest(term=term):
                self.assertContains(response, f'>{term}<')
        self.assertContains(response, 'não é depósito bancário nem dinheiro')
        self.assertContains(response, 'DY são as iniciais')
        self.assertContains(response, 'a perda pode superar o valor depositado')
        self.assertContains(response, 'não estão cobertos pela garantia')
        for explanation in (
            'LCI significa Letra de Crédito Imobiliário e LCA significa Letra',
            'CRI significa Certificado de Recebíveis Imobiliários e CRA',
            'ON significa ação ordinária; PN significa ação preferencial',
            'ETF vem de “Exchange Traded Fund”',
            'Selic significa Sistema Especial de Liquidação e de Custódia',
            'CDI significa Certificado de Depósito Interbancário',
            'IPCA significa Índice Nacional de Preços ao Consumidor Amplo',
            'CVM significa Comissão de Valores Mobiliários',
            'FGC significa Fundo Garantidor de Créditos',
        ):
            with self.subTest(explanation=explanation):
                self.assertContains(response, explanation)

    def test_glossary_search_matches_acronyms_and_meanings(self):
        response = self.client.get(
            reverse('caixa:market_glossary'),
            {'q': 'dólar'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'USD')
        self.assertContains(response, 'USDT')
        self.assertNotContains(response, 'id="termo-roi"')

    def test_glossary_finds_yield_when_user_types_common_misspelling(self):
        response = self.client.get(
            reverse('caixa:market_glossary'),
            {'q': 'YEALD'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="termo-yield"')
        self.assertContains(response, 'A grafia correta é')
        self.assertNotContains(response, 'id="termo-dy"')

    def test_glossary_shows_empty_state_for_unknown_term(self):
        response = self.client.get(
            reverse('caixa:market_glossary'),
            {'q': 'termo inexistente'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Não encontramos esse termo')
        self.assertContains(response, 'Ver todos os termos')


class RetirementCalculatorTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(
            username='planejamento',
            password='SenhaSegura2026!',
        )
        self.client.force_login(user)
        market_data_patch = patch(
            'caixa.context_processors.get_market_summary',
            return_value={
                'configured': False,
                'items': [],
                'missing': [],
                'error': '',
            },
        )
        market_data_patch.start()
        self.addCleanup(market_data_patch.stop)

    def test_calculator_shows_educational_assumptions(self):
        response = self.client.get(reverse('caixa:retirement_calculator'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'dados observados')
        self.assertContains(response, 'últimos 12 meses')
        self.assertContains(response, 'não paga renda mensal automática')

    @patch('caixa.views.get_retirement_comparisons')
    def test_calculator_displays_market_based_comparisons(
        self,
        get_comparisons,
    ):
        get_comparisons.return_value = {
            'comparisons': [{
                'symbol': 'MXRF11',
                'name': 'FII de recebíveis',
                'asset_type': 'Fundo imobiliário',
                'unit_label': 'cotas',
                'current_price': Decimal('8.58'),
                'distribution_per_share_12m': Decimal('1.14'),
                'annual_yield': Decimal('13.2867'),
                'units': 18948,
                'estimated_capital': Decimal('162573.84'),
                'estimated_monthly_income': Decimal('1800.06'),
                'period_start': '17/11/2025',
                'period_end': '17/11/2026',
                'source_date': '17/11/2026',
            }],
            'errors': [],
            'period_start': '17/11/2025',
            'period_end': '17/11/2026',
            'quotes_updated_at': '17/11/2026 10:00',
        }

        response = self.client.post(
            reverse('caixa:retirement_calculator'),
            {'monthly_income': '1800.00'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['monthly_income'], Decimal('1800.00'))
        self.assertContains(response, 'R$ 1.800,00 POR MÊS')
        self.assertContains(response, '18.948 cotas')
        self.assertContains(response, 'R$ 162.573,84')
        get_comparisons.assert_called_once_with(Decimal('1800.00'))

    def test_calculator_rejects_zero_monthly_goal(self):
        response = self.client.post(
            reverse('caixa:retirement_calculator'),
            {'monthly_income': '0'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context['monthly_income'])
        self.assertIn('monthly_income', response.context['form'].errors)

    def test_calculator_requires_login(self):
        self.client.logout()

        response = self.client.get(reverse('caixa:retirement_calculator'))

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("caixa:retirement_calculator")}',
        )


class MarketDataTests(TestCase):
    def setUp(self):
        cache.clear()

    def tearDown(self):
        cache.clear()

    def test_missing_api_key_returns_configuration_message_without_request(self):
        with patch.dict(os.environ, {'BRAPI_API_KEY': ''}):
            with patch('caixa.market_data._api_get') as api_get:
                summary = market_data.get_market_summary()

        self.assertFalse(summary['configured'])
        self.assertIn('BRAPI_API_KEY', summary['error'])
        api_get.assert_not_called()

    def test_retirement_data_sums_paid_dividends_and_fii_income_only(self):
        fixed_today = date(2026, 11, 17)
        stock_response = {
            'results': [{
                'symbol': 'PETR4',
                'data': {
                    'cashDividends': [
                        {
                            'label': 'DIVIDENDO',
                            'rate': 0.5,
                            'paymentDate': '2026-01-15T03:00:00.000Z',
                        },
                        {
                            'label': 'JCP',
                            'rate': 0.25,
                            'paymentDate': '2026-11-18T03:00:00.000Z',
                        },
                        {
                            'label': 'JCP',
                            'rate': 0.1,
                            'paymentDate': '2025-11-16T03:00:00.000Z',
                        },
                    ],
                },
            }],
        }
        fii_response = {
            'dividends': [
                {
                    'symbol': 'MXRF11',
                    'label': 'RENDIMENTO',
                    'rawRate': 0.1,
                    'paymentDate': '2026-10-15T03:00:00.000Z',
                },
                {
                    'symbol': 'MXRF11',
                    'label': 'AMORTIZAÇÃO',
                    'rawRate': 5,
                    'paymentDate': '2026-10-15T03:00:00.000Z',
                },
                {
                    'symbol': 'MXRF11',
                    'label': 'RENDIMENTO',
                    'rawRate': 0.5,
                    'paymentDate': '2026-11-18T03:00:00.000Z',
                },
            ],
        }
        treasury_response = {
            'results': [{
                'symbol': market_data.TREASURY_SELIC_SYMBOL,
                'buyRate': 0.11,
                'baseDate': '2026-11-13',
            }],
        }

        with patch.dict(os.environ, {'BRAPI_API_KEY': 'test-key'}):
            with patch(
                'caixa.market_data.timezone.localdate',
                return_value=fixed_today,
            ):
                with patch(
                    'caixa.market_data._api_get',
                    side_effect=[
                        stock_response,
                        fii_response,
                        treasury_response,
                    ],
                ):
                    with patch(
                        'caixa.market_data._bcb_latest_selic',
                        return_value=(fixed_today, Decimal('13.75')),
                    ):
                        result = market_data._fetch_retirement_market_data()

        self.assertEqual(result['stocks']['PETR4'], Decimal('0.5'))
        self.assertEqual(result['fiis']['MXRF11'], Decimal('0.1'))
        self.assertEqual(
            result['treasury']['annual_yield'].quantize(Decimal('0.0001')),
            Decimal('13.8751'),
        )

    def test_retirement_comparisons_calculate_units_and_required_capital(self):
        cached_data = {
            'stocks': {'PETR4': Decimal('12')},
            'fiis': {'MXRF11': Decimal('1.2')},
            'treasury': {
                'annual_yield': Decimal('12'),
                'spread': Decimal('0.1'),
                'selic_rate': Decimal('11.9'),
                'selic_date': '16/11/2026',
                'treasury_date': '2026-11-16',
            },
            'errors': [],
        }
        summary = {
            'items': [
                {'symbol': 'PETR4', 'value': 10},
                {'symbol': 'MXRF11', 'value': 5},
            ],
            'quotes_updated_at': '17/11/2026 10:00',
        }

        with patch(
            'caixa.market_data.cache.get',
            return_value=cached_data,
        ):
            with patch(
                'caixa.market_data.get_market_summary',
                return_value=summary,
            ):
                with patch(
                    'caixa.market_data.timezone.localdate',
                    return_value=date(2026, 11, 17),
                ):
                    result = market_data.get_retirement_comparisons(
                        Decimal('10'),
                    )

        by_symbol = {
            item['symbol']: item
            for item in result['comparisons']
        }
        self.assertEqual(by_symbol['PETR4']['units'], 10)
        self.assertEqual(
            by_symbol['PETR4']['estimated_capital'],
            Decimal('100.00'),
        )
        self.assertEqual(by_symbol['MXRF11']['units'], 100)
        self.assertEqual(
            by_symbol['MXRF11']['estimated_capital'],
            Decimal('500.00'),
        )
        self.assertEqual(
            by_symbol['TESOURO-SELIC-2031']['estimated_capital'],
            Decimal('1000.00'),
        )
        self.assertEqual(
            by_symbol['TESOURO-SELIC-2031']['selic_rate'],
            Decimal('11.9'),
        )

    def test_market_summary_builds_quotes_and_sparklines_and_caches_them(self):
        payloads = {
            '/stocks/quote': {
                'results': [
                    {
                        'symbol': symbol,
                        'data': {
                            'regularMarketPrice': 100,
                            'regularMarketChangePercent': 1.25,
                            'regularMarketTime': '2026-11-15T16:00:00Z',
                        },
                    }
                    for symbol in market_data.QUOTE_SYMBOLS
                ],
            },
            '/currency': {
                'currency': [
                    {
                        'fromCurrency': pair.split('-')[0],
                        'toCurrency': 'BRL',
                        'bidPrice': '5.25',
                        'percentageChange': '0.5',
                        'updatedAtDate': '2026-11-15 16:00:00',
                    }
                    for pair in market_data.CURRENCY_PAIRS
                ],
            },
            '/stocks/historical': {
                'results': [
                    {
                        'symbol': symbol,
                        'data': {
                            'historicalDataPrice': [
                                {'close': 100, 'adjustedClose': 100},
                                {'close': 102, 'adjustedClose': 102},
                            ],
                        },
                    }
                    for symbol in market_data.STOCK_SYMBOLS
                ],
            },
            '/fii/historical': {
                'fiis': [
                    {
                        'symbol': symbol,
                        'historicalDataPrice': [
                            {'close': 100, 'adjustedClose': 100},
                            {'close': 102, 'adjustedClose': 102},
                        ],
                    }
                    for symbol in market_data.FII_SYMBOLS
                ],
            },
            '/currency/historical': {
                'results': [
                    {
                        'pair': pair,
                        'observations': [
                            {'value': 5.2},
                            {'value': 5.25},
                        ],
                    }
                    for pair in market_data.CURRENCY_PAIRS
                ],
            },
        }

        def fake_api_get(path, _params, _api_key):
            return payloads[path]

        with patch.dict(os.environ, {'BRAPI_API_KEY': 'test-key'}):
            with patch(
                'caixa.market_data._api_get',
                side_effect=fake_api_get,
            ) as api_get:
                summary = market_data.get_market_summary()
                cached_summary = market_data.get_market_summary()

        self.assertEqual(len(summary['items']), 10)
        self.assertEqual(
            [item['label'] for item in summary['items']],
            [
                'USD', 'IBOV', 'EUR', 'JPY', 'PETR4', 'ITUB4',
                'VALE3', 'HASH11', 'MXRF11', 'HGLG11',
            ],
        )
        self.assertTrue(all(item['series'] for item in summary['items']))
        self.assertEqual(cached_summary, summary)
        self.assertEqual(api_get.call_count, 5)

    def test_free_plan_fallback_shows_available_stocks_and_explains_currency_limit(self):
        def fake_api_get(path, params, _api_key):
            if path in ('/stocks/quote', '/stocks/historical') and ',' in params['symbols']:
                raise market_data.MarketDataError(
                    'O plano permite um ativo por requisição.',
                    status_code=400,
                    code='QUOTES_PER_REQUEST_EXCEEDED',
                )
            if path == '/currency':
                raise market_data.MarketDataError(
                    'Câmbio requer o plano Startup.',
                    status_code=403,
                    code='FEATURE_NOT_AVAILABLE',
                )
            if path == '/stocks/quote':
                return {
                    'results': [{
                        'symbol': params['symbols'],
                        'data': {
                            'regularMarketPrice': 100,
                            'regularMarketChangePercent': 1,
                            'regularMarketTime': '2026-11-15T16:00:00Z',
                        },
                    }],
                }
            if path == '/stocks/historical':
                return {
                    'results': [{
                        'symbol': params['symbols'],
                        'data': {
                            'historicalDataPrice': [
                                {'close': 100, 'adjustedClose': 100},
                                {'close': 101, 'adjustedClose': 101},
                            ],
                        },
                    }],
                }
            if path == '/fii/historical':
                return {
                    'fiis': [{
                        'symbol': params['symbols'],
                        'historicalDataPrice': [
                            {'close': 100, 'adjustedClose': 100},
                            {'close': 101, 'adjustedClose': 101},
                        ],
                    }],
                }
            self.fail(f'Requisição inesperada: {path}')

        with patch.dict(os.environ, {'BRAPI_API_KEY': 'test-key'}):
            with patch(
                'caixa.market_data._api_get',
                side_effect=fake_api_get,
            ):
                summary = market_data.get_market_summary()

        self.assertEqual(len(summary['items']), 7)
        self.assertNotIn('Câmbio indisponível neste plano', summary['error'])
        self.assertEqual(summary['missing'], [])

    def test_market_json_endpoint_requires_login(self):
        response = self.client.get(reverse('caixa:market_summary'))

        self.assertRedirects(
            response,
            f'{reverse("login")}?next={reverse("caixa:market_summary")}',
        )


class DashboardTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='participante',
            password='SenhaSegura2026!',
        )
        UserProfile.objects.create(
            user=self.user,
            work_profile=UserProfile.WorkProfile.APP_DRIVER,
        )
        self.client.force_login(self.user)
        market_data_patch = patch(
            'caixa.views.get_market_summary',
            return_value={
                'configured': False,
                'items': [],
                'missing': [],
                'error': 'Configure BRAPI_API_KEY.',
            },
        )
        market_data_patch.start()
        self.addCleanup(market_data_patch.stop)
        header_market_data_patch = patch(
            'caixa.context_processors.get_market_summary',
            return_value={
                'configured': False,
                'items': [],
                'missing': [],
                'error': 'Configure BRAPI_API_KEY.',
            },
        )
        header_market_data_patch.start()
        self.addCleanup(header_market_data_patch.stop)

    def test_dashboard_sums_only_today_movements_for_current_user(self):
        today = timezone.localdate()
        Movement.objects.create(
            user=self.user,
            kind=Movement.Kind.INCOME,
            description='Corridas',
            amount=Decimal('120.00'),
            date=today,
        )
        Movement.objects.create(
            user=self.user,
            kind=Movement.Kind.EXPENSE,
            description='Combustível',
            amount=Decimal('25.50'),
            date=today,
        )
        Movement.objects.create(
            user=self.user,
            kind=Movement.Kind.INCOME,
            description='Dia anterior',
            amount=Decimal('500.00'),
            date=today - timedelta(days=1),
        )
        other_user = User.objects.create_user(
            username='outra_pessoa',
            password='OutraSenha2026!',
        )
        Movement.objects.create(
            user=other_user,
            kind=Movement.Kind.INCOME,
            description='Dado privado de outra pessoa',
            amount=Decimal('900.00'),
            date=today,
        )

        response = self.client.get(reverse('caixa:dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '120,00')
        self.assertContains(response, '25,50')
        self.assertContains(response, '94,50')
        self.assertContains(response, 'Meu painel · Motorista de aplicativo')
        self.assertContains(
            response,
            f'aria-label="Abrir Meu painel de {self.user.username}"',
        )
        self.assertContains(response, 'Simular aposentadoria')
        self.assertContains(response, 'Vamos organizar')
        self.assertContains(response, 'Resultado de hoje')
        self.assertContains(response, 'Entradas registradas menos saídas registradas hoje.')
        self.assertNotContains(response, 'Não é o saldo da sua conta bancária.')
        self.assertContains(response, 'Registrar entrada ou saída')
        self.assertContains(response, 'Registre cada valor recebido ou gasto uma vez.')
        self.assertContains(response, 'A caixinha só registra o valor; não transfere dinheiro.')
        self.assertContains(response, 'id="id_reserve_amount"')
        self.assertContains(response, 'Quanto você quer guardar? (R$)')
        self.assertContains(response, 'Selecione</option>')
        self.assertNotContains(response, 'Select an option')
        self.assertNotContains(response, '500,00')
        self.assertNotContains(response, '900,00')
        self.assertNotContains(response, 'Dado privado de outra pessoa')

    def test_valid_movement_is_saved_for_current_user(self):
        response = self.client.post(
            reverse('caixa:dashboard'),
            {
                'action': 'movement',
                'kind': 'income',
                'description': 'Corrida',
                'amount': '45.90',
            },
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        movement = Movement.objects.get()
        self.assertEqual(movement.amount, Decimal('45.90'))
        self.assertEqual(movement.user, self.user)

    def test_invalid_movement_is_not_saved(self):
        response = self.client.post(
            reverse('caixa:dashboard'),
            {
                'action': 'movement',
                'kind': 'expense',
                'description': 'Almoço',
                'amount': '0',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Movement.objects.count(), 0)
        self.assertContains(response, 'Informe um valor maior que zero.')

    def test_reserve_is_private_and_does_not_change_net_profit(self):
        today = timezone.localdate()
        Movement.objects.create(
            user=self.user,
            kind=Movement.Kind.INCOME,
            description='Corridas',
            amount=Decimal('100.00'),
            date=today,
        )
        other_user = User.objects.create_user(
            username='outra_pessoa',
            password='OutraSenha2026!',
        )
        ReserveContribution.objects.create(
            user=other_user,
            amount=Decimal('70.00'),
        )

        response = self.client.post(
            reverse('caixa:dashboard'),
            {'action': 'reserve', 'amount': '20.00'},
        )

        self.assertRedirects(response, reverse('caixa:dashboard'))
        self.assertEqual(
            ReserveContribution.objects.filter(user=self.user).count(),
            1,
        )
        dashboard = self.client.get(reverse('caixa:dashboard'))
        self.assertEqual(dashboard.context['net'], Decimal('100.00'))
        self.assertEqual(dashboard.context['reserve_today'], Decimal('20.00'))
        self.assertEqual(dashboard.context['reserve_total'], Decimal('20.00'))
        self.assertNotContains(dashboard, '70,00')

    def test_invalid_reserve_contribution_is_not_saved(self):
        response = self.client.post(
            reverse('caixa:dashboard'),
            {'action': 'reserve', 'amount': '0'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ReserveContribution.objects.count(), 0)
        self.assertContains(response, 'Informe um valor maior que zero.')

    def test_reserve_text_changes_for_personal_profile(self):
        self.user.financial_profile.work_profile = (
            UserProfile.WorkProfile.PERSONAL
        )
        self.user.financial_profile.save()

        response = self.client.get(reverse('caixa:dashboard'))

        self.assertContains(response, 'Reserva de emergência')
        self.assertNotContains(response, 'Caixinha de manutenção')
