# Meu Saldo Inteligente

Aplicação web mobile-first de educação financeira para a comunidade, com trilhas de conhecimento e ferramentas de organização financeira. No cadastro, cada pessoa informa seu vínculo de trabalho e pode, opcionalmente, selecionar uma faixa aproximada de renda mensal pessoal; o painel de caixa e a reserva de emergência adaptam os exemplos, inclusive para motoristas de aplicativo. Ao abrir a reserva pela primeira vez, uma orientação explica sua finalidade, como calcular uma meta de referência com base nas despesas essenciais (seis meses é uma referência comum, não uma regra fixa) e por que a liquidez importa. Os valores da reserva são apenas registrados no aplicativo; não há movimentação bancária.

O contexto extensionista, o escopo e as etapas do trabalho estão documentados em [`docs/BASE_DO_PROJETO.md`](docs/BASE_DO_PROJETO.md).
Os modelos, relacionamentos e serviços da aplicação estão em [`docs/DIAGRAMA_CLASSES_E_SERVICOS.md`](docs/DIAGRAMA_CLASSES_E_SERVICOS.md).

## Requisitos

- Python 3.12 ou superior
- pip

## Executar localmente no Windows

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` no navegador. Se ainda não houver ambiente virtual, crie-o com `python -m venv .venv`.

Crie uma conta em `http://127.0.0.1:8000/cadastro/`, informando nome, login, senha e o perfil que melhor descreve seu uso. Você pode alterar o nome ou perfil pelo link do perfil no painel. O sistema possui login; os lançamentos e valores da caixinha são associados à conta e separados dos dados das demais pessoas.

Para produção, configure `DJANGO_DEBUG=False`, `DJANGO_SECRET_KEY` com uma chave secreta forte e exclusiva, e `DJANGO_ALLOWED_HOSTS` com os domínios permitidos. O valor de desenvolvimento usado automaticamente quando `DEBUG` está ativo não deve ser usado em produção.

As trilhas de educação financeira são acessíveis após entrar na conta, em `http://127.0.0.1:8000/trilhas/`, e mostram uma lição por vez, com progresso guardado na sessão do navegador e ilustrações locais para contextualizar os temas. O conteúdo inclui inflação, IPCA, Selic, reserva para imprevistos, CDB, Tesouro IPCA+, fundos, dólar e Bitcoin. O simulador de aposentadoria compara uma meta de renda mensal com a taxa observada do Tesouro Selic 2031 e com proventos pagos nos últimos 12 meses por ações e FIIs selecionados, usando cotações atuais. As estimativas são brutas, não representam pagamentos garantidos nem recomendação de investimento e não consideram impostos, taxas ou inflação.

O glossário financeiro em `http://127.0.0.1:8000/glossario/` explica termos e siglas como Yield, CDB, LCI/LCA, Selic, CDI, IPCA, Ibovespa, B3 e FGC, com busca e exemplos simples. Também explica contratos futuros e seus riscos, incluindo margem de garantia, ajustes diários e alavancagem.

O cabeçalho do painel pode exibir cotações e gráficos históricos compactos de USD/BRL, Ibovespa, EUR/BRL, JPY/BRL, PETR4, ITUB4, VALE3, HASH11, MXRF11 e HGLG11. A integração usa a API brapi.dev, atualiza os dados em cache a cada 15 minutos e atualiza os cartões abertos no navegador nesse intervalo. O câmbio é baseado na PTAX, cuja cotação é diária, e os minigráficos mostram o histórico diário de um mês. Para habilitar, obtenha uma chave e configure `BRAPI_API_KEY` no ambiente do servidor antes de iniciar o Django; nunca coloque a chave no código do navegador ou no repositório. No plano gratuito, os ativos são consultados um por vez e a API não oferece os dados de câmbio; os cartões de ativos disponíveis ainda são exibidos, com aviso para os dados indisponíveis. A cobertura de moedas, fundos e a frequência dependem do plano da API.

Os dados ficam no banco SQLite local. Esta versão é um protótipo acadêmico; antes de publicar ou usar com dados reais, configure as proteções de produção do Django e avalie os cuidados necessários para proteger dados pessoais e financeiros.
