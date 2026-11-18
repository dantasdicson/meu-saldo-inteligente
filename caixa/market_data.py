import json
import os
from datetime import datetime, timedelta, timezone as datetime_timezone
from decimal import Decimal, InvalidOperation, ROUND_CEILING
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.core.cache import cache
from django.utils import timezone


CACHE_KEY = 'market_summary_v4'
CACHE_TTL_SECONDS = 15 * 60
RETIREMENT_CACHE_KEY = 'retirement_market_data_v4'
RETIREMENT_CACHE_TTL_SECONDS = 60 * 60
BASE_URL = 'https://brapi.dev/api/v2'
STOCK_SYMBOLS = ('^BVSP', 'PETR4', 'ITUB4', 'VALE3', 'HASH11')
FII_SYMBOLS = ('MXRF11', 'HGLG11')
QUOTE_SYMBOLS = (*STOCK_SYMBOLS, *FII_SYMBOLS)
CURRENCY_PAIRS = ('USD-BRL', 'EUR-BRL', 'JPY-BRL')
ASSET_INFO = {
    'USD-BRL': ('USD', 'Dólar'),
    '^BVSP': ('IBOV', 'Ibovespa'),
    'EUR-BRL': ('EUR', 'Euro'),
    'JPY-BRL': ('JPY', 'Iene'),
    'PETR4': ('PETR4', 'Petrobras'),
    'ITUB4': ('ITUB4', 'Itaú Unibanco'),
    'VALE3': ('VALE3', 'Vale'),
    'HASH11': ('HASH11', 'ETF de criptoativos'),
    'MXRF11': ('MXRF11', 'FII de recebíveis'),
    'HGLG11': ('HGLG11', 'FII de logística'),
}
RETIREMENT_STOCKS = ('PETR4', 'ITUB4', 'VALE3')
RETIREMENT_FIIS = ('MXRF11', 'HGLG11')
TREASURY_SELIC_SYMBOL = 'tesouro-selic-01032031'


class MarketDataError(Exception):
    def __init__(self, message, status_code=None, code=None):
        super().__init__(message)
        self.status_code = status_code
        self.code = code


def _api_get(path, params, api_key):
    url = f'{BASE_URL}{path}?{urlencode(params)}'
    request = Request(
        url,
        headers={
            'Accept': 'application/json',
            'Authorization': f'Bearer {api_key}',
            'User-Agent': 'MeuSaldoInteligente/1.0',
        },
    )
    try:
        with urlopen(request, timeout=8) as response:
            return json.loads(response.read().decode('utf-8'))
    except HTTPError as error:
        try:
            error_payload = json.loads(error.read().decode('utf-8'))
        except (UnicodeDecodeError, json.JSONDecodeError):
            error_payload = {}
        raise MarketDataError(
            error_payload.get(
                'message',
                f'A fonte de cotações respondeu com erro HTTP {error.code}.',
            ),
            status_code=error.code,
            code=error_payload.get('code'),
        ) from error
    except (URLError, TimeoutError) as error:
        raise MarketDataError(
            'Não foi possível conectar à fonte de cotações.'
        ) from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise MarketDataError(
            'A fonte de cotações retornou uma resposta inválida.'
        ) from error


def _fetch_stocks(path, params, api_key):
    try:
        return _api_get(path, params, api_key), []
    except MarketDataError as error:
        if error.code != 'QUOTES_PER_REQUEST_EXCEEDED':
            raise

    results = []
    errors = []
    for symbol in params['symbols'].split(','):
        try:
            payload = _api_get(
                path,
                {**params, 'symbols': symbol},
                api_key,
            )
        except MarketDataError as error:
            errors.append(f'{symbol}: {error}')
            continue
        results.extend(payload.get('results', []))
    return {'results': results}, errors


def _fetch_fii_history(api_key):
    params = {
        'symbols': ','.join(FII_SYMBOLS),
        'range': '1mo',
        'interval': '1d',
        'sortOrder': 'asc',
    }
    try:
        return _api_get('/fii/historical', params, api_key), []
    except MarketDataError as error:
        if error.code != 'QUOTES_PER_REQUEST_EXCEEDED':
            return {'fiis': []}, [str(error)]

    fiis = []
    errors = []
    for symbol in FII_SYMBOLS:
        try:
            response = _api_get(
                '/fii/historical',
                {**params, 'symbols': symbol},
                api_key,
            )
        except MarketDataError as error:
            errors.append(f'{symbol}: {error}')
            continue
        fiis.extend(response.get('fiis', []))
    return {'fiis': fiis}, errors


def _decimal(value):
    try:
        number = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return None
    return number if number.is_finite() else None


def _sparkline(values):
    points = [_decimal(value) for value in values]
    points = [point for point in points if point is not None]
    if len(points) < 2:
        return ''

    low, high = min(points), max(points)
    span = high - low
    if span == 0:
        y_values = [Decimal('50')] * len(points)
    else:
        y_values = [
            Decimal('90') - (point - low) * Decimal('80') / span
            for point in points
        ]
    denominator = len(points) - 1
    return ' '.join(
        f'{index * 100 / denominator:.1f},{y:.1f}'
        for index, y in enumerate(y_values)
    )


def _utc_datetime(value):
    if not value:
        return ''
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except (AttributeError, ValueError):
        return str(value)
    if timezone.is_naive(parsed):
        parsed = timezone.make_aware(parsed, timezone=datetime_timezone.utc)
    return timezone.localtime(parsed).strftime('%d/%m %H:%M')


def _build_market_data(payloads, provider_errors):
    (
        stock_quotes,
        currency_quotes,
        stock_history,
        currency_history,
        fii_history,
    ) = payloads
    stock_by_symbol = {
        quote.get('symbol') or quote.get('requestedSymbol'): quote.get('data', {})
        for quote in stock_quotes.get('results', [])
    }
    currency_by_pair = {
        f"{quote.get('fromCurrency')}-{quote.get('toCurrency')}": quote
        for quote in currency_quotes.get('currency', [])
    }
    stock_series = {
        result.get('symbol'): [
            point.get('adjustedClose') or point.get('close')
            for point in result.get('data', {}).get('historicalDataPrice', [])
        ]
        for result in stock_history.get('results', [])
    }
    currency_series = {
        result.get('pair'): [
            observation.get('value')
            for observation in result.get('observations', [])
        ]
        for result in currency_history.get('results', [])
    }
    fii_series = {
        fii.get('symbol'): [
            point.get('adjustedClose') or point.get('close')
            for point in fii.get('historicalDataPrice', [])
        ]
        for fii in fii_history.get('fiis', [])
    }

    items = []
    missing = []
    for symbol, (label, name) in ASSET_INFO.items():
        if symbol in currency_by_pair:
            quote = currency_by_pair[symbol]
            value = _decimal(quote.get('bidPrice'))
            change = _decimal(quote.get('percentageChange'))
            updated_at = quote.get('updatedAtDate', '')
            series = currency_series.get(symbol, [])
            currency = True
        else:
            quote = stock_by_symbol.get(symbol)
            if quote is None:
                if symbol not in CURRENCY_PAIRS:
                    missing.append(label)
                continue
            value = _decimal(quote.get('regularMarketPrice'))
            change = _decimal(quote.get('regularMarketChangePercent'))
            updated_at = _utc_datetime(quote.get('regularMarketTime'))
            series = fii_series.get(symbol, stock_series.get(symbol, []))
            currency = False

        if value is None:
            missing.append(label)
            continue

        items.append({
            'symbol': symbol,
            'label': label,
            'name': name,
            'value': float(value),
            'change': float(change) if change is not None else None,
            'updated_at': updated_at,
            'series': _sparkline(series),
            'currency': currency,
            'decimals': 0 if symbol == '^BVSP' else 3 if symbol == 'JPY-BRL' else 2,
        })

    error_messages = list(provider_errors)
    if missing:
        error_messages.append(
            'A fonte não retornou cotação para: ' + ', '.join(missing) + '.'
        )

    return {
        'configured': True,
        'items': items,
        'missing': missing,
        'quotes_updated_at': timezone.localtime().strftime('%d/%m %H:%M'),
        'error': ' '.join(error_messages),
    }


def get_market_summary(force_refresh=False):
    api_key = os.environ.get('BRAPI_API_KEY', '').strip()
    if not api_key:
        return {
            'configured': False,
            'items': [],
            'missing': [],
            'error': (
                'Configure a variável BRAPI_API_KEY no ambiente do servidor '
                'para carregar as cotações.'
            ),
        }

    cached = cache.get(CACHE_KEY)
    if cached is not None and not force_refresh:
        return cached

    provider_errors = []
    empty_response = {'results': []}
    stock_quotes = empty_response
    stock_history = empty_response
    fii_history = {'fiis': []}
    currency_quotes = {'currency': []}
    currency_history = {'results': []}

    try:
        stock_quotes, errors = _fetch_stocks(
            '/stocks/quote',
            {'symbols': ','.join(QUOTE_SYMBOLS)},
            api_key,
        )
        provider_errors.extend(errors)
    except MarketDataError as error:
        provider_errors.append(f'Ações e Ibovespa: {error}')

    try:
        stock_history, errors = _fetch_stocks(
            '/stocks/historical',
            {
                'symbols': ','.join(STOCK_SYMBOLS),
                'range': '1mo',
                'interval': '1d',
                'sortOrder': 'asc',
            },
            api_key,
        )
        provider_errors.extend(errors)
    except MarketDataError as error:
        provider_errors.append(f'Histórico das ações: {error}')

    fii_history, errors = _fetch_fii_history(api_key)
    provider_errors.extend(errors)

    try:
        currency_quotes = _api_get(
            '/currency',
            {'currency': ','.join(CURRENCY_PAIRS)},
            api_key,
        )
        currency_history = _api_get(
            '/currency/historical',
            {
                'currency': ','.join(CURRENCY_PAIRS),
                'limit': 10,
                'sortOrder': 'asc',
            },
            api_key,
        )
    except MarketDataError as error:
        if error.status_code != 403:
            provider_errors.append(f'Câmbio: {error}')

    result = _build_market_data(
        (
            stock_quotes,
            currency_quotes,
            stock_history,
            currency_history,
            fii_history,
        ),
        provider_errors,
    )

    cache.set(CACHE_KEY, result, CACHE_TTL_SECONDS)
    return result


def _bcb_latest_selic():
    today = timezone.localdate()
    start_date = today - timedelta(days=30)
    params = urlencode({
        'formato': 'json',
        'dataInicial': start_date.strftime('%d/%m/%Y'),
        'dataFinal': today.strftime('%d/%m/%Y'),
    })
    url = (
        'https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?'
        f'{params}'
    )
    request = Request(url, headers={'Accept': 'application/json'})
    try:
        with urlopen(request, timeout=8) as response:
            observations = json.loads(response.read().decode('utf-8'))
    except HTTPError as error:
        raise MarketDataError(
            f'O Banco Central respondeu com erro HTTP {error.code}.',
            status_code=error.code,
        ) from error
    except (URLError, TimeoutError) as error:
        raise MarketDataError(
            'Não foi possível consultar a taxa Selic no Banco Central.'
        ) from error
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise MarketDataError(
            'O Banco Central retornou uma resposta inválida para a Selic.'
        ) from error

    valid_observations = []
    for observation in observations:
        try:
            observed_on = datetime.strptime(
                observation['data'],
                '%d/%m/%Y',
            ).date()
            value = _decimal(observation['valor'])
        except (KeyError, TypeError, ValueError):
            continue
        if value is not None and observed_on <= today:
            valid_observations.append((observed_on, value))

    if not valid_observations:
        raise MarketDataError(
            'Não há uma observação recente válida da Selic no Banco Central.'
        )
    return max(valid_observations, key=lambda observation: observation[0])


def _build_income_comparison(
    *,
    symbol,
    name,
    asset_type,
    current_price,
    distribution_per_share,
    monthly_target,
    period_start,
    period_end,
    source_date,
):
    if current_price is None or current_price <= 0 or distribution_per_share <= 0:
        return None

    average_monthly_per_share = distribution_per_share / Decimal('12')
    if average_monthly_per_share <= 0:
        return None
    units = (monthly_target / average_monthly_per_share).to_integral_value(
        rounding=ROUND_CEILING,
    )
    estimated_monthly_income = units * average_monthly_per_share
    annual_yield = distribution_per_share / current_price * Decimal('100')
    return {
        'symbol': symbol,
        'name': name,
        'asset_type': asset_type,
        'unit_label': 'cotas' if asset_type == 'Fundo imobiliário' else 'ações',
        'current_price': current_price,
        'distribution_per_share_12m': distribution_per_share,
        'annual_yield': annual_yield,
        'units': int(units),
        'estimated_capital': (units * current_price).quantize(Decimal('0.01')),
        'estimated_monthly_income': estimated_monthly_income.quantize(
            Decimal('0.01'),
        ),
        'period_start': period_start.strftime('%d/%m/%Y'),
        'period_end': period_end.strftime('%d/%m/%Y'),
        'source_date': source_date,
    }


def get_retirement_comparisons(monthly_target):
    cached = cache.get(RETIREMENT_CACHE_KEY)
    if cached is None:
        cached = _fetch_retirement_market_data()
        cache.set(
            RETIREMENT_CACHE_KEY,
            cached,
            RETIREMENT_CACHE_TTL_SECONDS,
        )

    today = timezone.localdate()
    period_start = today - timedelta(days=365)
    market_summary = get_market_summary()
    quote_items = {
        item['symbol']: item
        for item in market_summary.get('items', [])
    }
    prices = {
        symbol: _decimal(item['value'])
        for symbol, item in quote_items.items()
    }

    comparisons = []
    errors = list(cached['errors'])
    selic_data = cached.get('treasury')
    if selic_data:
        annual_yield = selic_data['annual_yield']
        estimated_capital = (
            monthly_target * Decimal('1200') / annual_yield
        ).quantize(Decimal('0.01'))
        comparisons.append({
            'symbol': 'TESOURO-SELIC-2031',
            'name': 'Tesouro Selic 2031',
            'asset_type': 'Tesouro Direto',
            'annual_yield': annual_yield,
            'estimated_capital': estimated_capital,
            'estimated_monthly_income': monthly_target,
            'selic_rate': selic_data['selic_rate'],
            'rate_date': selic_data['selic_date'],
            'treasury_date': selic_data['treasury_date'],
            'spread': selic_data['spread'],
        })

    for symbol in RETIREMENT_STOCKS:
        total_distributions = cached['stocks'].get(symbol)
        if total_distributions is None:
            errors.append(
                f'Não há dados de proventos de {symbol} para o período consultado.'
            )
            continue
        if prices.get(symbol) is None:
            errors.append(f'A cotação atual de {symbol} está indisponível.')
            continue
        comparison = _build_income_comparison(
            symbol=symbol,
            name=ASSET_INFO[symbol][1],
            asset_type='Ação',
            current_price=prices.get(symbol),
            distribution_per_share=total_distributions,
            monthly_target=monthly_target,
            period_start=period_start,
            period_end=today,
            source_date=quote_items[symbol].get('updated_at', ''),
        )
        if comparison:
            comparisons.append(comparison)
        else:
            errors.append(
                f'Não há proventos positivos de {symbol} no período consultado.'
            )

    for symbol in RETIREMENT_FIIS:
        total_distributions = cached['fiis'].get(symbol)
        if total_distributions is None:
            errors.append(
                f'Não há dados de rendimentos de {symbol} para o período consultado.'
            )
            continue
        if prices.get(symbol) is None:
            errors.append(f'A cotação atual de {symbol} está indisponível.')
            continue
        comparison = _build_income_comparison(
            symbol=symbol,
            name=ASSET_INFO[symbol][1],
            asset_type='Fundo imobiliário',
            current_price=prices.get(symbol),
            distribution_per_share=total_distributions,
            monthly_target=monthly_target,
            period_start=period_start,
            period_end=today,
            source_date=quote_items[symbol].get('updated_at', ''),
        )
        if comparison:
            comparisons.append(comparison)
        else:
            errors.append(
                f'Não há rendimentos positivos de {symbol} no período consultado.'
            )

    return {
        'comparisons': comparisons,
        'errors': errors,
        'period_start': period_start.strftime('%d/%m/%Y'),
        'period_end': today.strftime('%d/%m/%Y'),
        'quotes_updated_at': market_summary.get('quotes_updated_at', ''),
    }


def _fetch_retirement_market_data():
    api_key = os.environ.get('BRAPI_API_KEY', '').strip()
    errors = []
    stocks = {}
    fiis = {}
    treasury = None
    today = timezone.localdate()
    period_start = today - timedelta(days=365)
    date_params = {
        'startDate': period_start.isoformat(),
        'endDate': today.isoformat(),
    }

    if not api_key:
        errors.append(
            'Configure BRAPI_API_KEY para consultar dividendos, FIIs e títulos públicos.'
        )
        return {'stocks': stocks, 'fiis': fiis, 'treasury': treasury, 'errors': errors}

    try:
        response = _api_get(
            '/stocks/dividends',
            {'symbols': ','.join(RETIREMENT_STOCKS), **date_params},
            api_key,
        )
        for result in response.get('results', []):
            symbol = result.get('symbol') or result.get('requestedSymbol')
            data = result.get('data', {})
            cash_events = data.get('cashDividends', [])
            amounts = [
                _decimal(event.get('rate'))
                for event in cash_events
                if (
                    event.get('label', '').upper() in {'DIVIDENDO', 'JCP'}
                    and _payment_in_period(
                        event.get('paymentDate'),
                        period_start,
                        today,
                    )
                )
            ]
            valid_amounts = [amount for amount in amounts if amount is not None]
            if symbol in RETIREMENT_STOCKS:
                stocks[symbol] = sum(valid_amounts, Decimal('0'))
    except MarketDataError as error:
        errors.append(f'Proventos de ações indisponíveis: {error}')

    try:
        response = _api_get(
            '/fii/dividends',
            {'symbols': ','.join(RETIREMENT_FIIS), **date_params},
            api_key,
        )
        for event in response.get('dividends', []):
            symbol = event.get('symbol')
            if (
                symbol not in RETIREMENT_FIIS
                or event.get('label', '').upper() != 'RENDIMENTO'
                or not _payment_in_period(
                    event.get('paymentDate'),
                    period_start,
                    today,
                )
            ):
                continue
            amount = _decimal(event.get('rawRate') or event.get('rate'))
            if amount is not None:
                fiis[symbol] = fiis.get(symbol, Decimal('0')) + amount
    except MarketDataError as error:
        errors.append(f'Rendimentos de fundos imobiliários indisponíveis: {error}')

    try:
        treasury_response = _api_get(
            '/treasury/indicators',
            {'symbols': TREASURY_SELIC_SYMBOL},
            api_key,
        )
        treasury_item = next(
            (
                item for item in treasury_response.get('results', [])
                if item.get('symbol') == TREASURY_SELIC_SYMBOL
            ),
            None,
        )
        if treasury_item is None:
            raise MarketDataError(
                'A taxa atual do Tesouro Selic 2031 não foi retornada.'
            )
        selic_date, selic_rate = _bcb_latest_selic()
        spread = _decimal(treasury_item.get('buyRate'))
        if spread is None:
            raise MarketDataError(
                'A taxa de compra do Tesouro Selic 2031 está indisponível.'
            )
        annual_yield = (
            (Decimal('1') + selic_rate / Decimal('100'))
            * (Decimal('1') + spread / Decimal('100'))
            - Decimal('1')
        ) * Decimal('100')
        treasury = {
            'annual_yield': annual_yield,
            'selic_rate': selic_rate,
            'spread': spread,
            'selic_date': selic_date.strftime('%d/%m/%Y'),
            'treasury_date': treasury_item.get('baseDate', ''),
        }
    except MarketDataError as error:
        errors.append(f'Tesouro Selic indisponível: {error}')

    return {
        'stocks': stocks,
        'fiis': fiis,
        'treasury': treasury,
        'errors': errors,
    }


def _payment_in_period(payment_date, period_start, period_end):
    if not payment_date:
        return False
    try:
        paid_on = datetime.fromisoformat(
            payment_date.replace('Z', '+00:00'),
        ).date()
    except (AttributeError, ValueError):
        return False
    return period_start <= paid_on <= period_end
