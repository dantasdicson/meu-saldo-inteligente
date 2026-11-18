MARKET_TERMS = [
    {
        'term': 'Yield',
        'acronym': 'Yield',
        'category': 'Rendimento',
        'short': 'Rendimento gerado por um investimento em determinado período.',
        'explanation': (
            '“Yield” é uma palavra em inglês que significa rendimento ou '
            'retorno. Não é uma sigla: é um termo genérico, e seu sentido '
            'depende do investimento e do cálculo usado. Um yield pode '
            'representar juros, dividendos ou outros pagamentos em relação '
            'ao preço ou ao valor aplicado. Confira sempre o período, se o '
            'número é bruto ou líquido e quais pagamentos entraram na conta. '
            'A grafia correta é “yield”; “yeald” é um erro de escrita comum.'
        ),
        'example': (
            'Na calculadora, o yield histórico é uma estimativa baseada nos '
            'proventos pagos em 12 meses divididos pela cotação atual. '
            'Pagamentos passados podem mudar e não garantem renda futura.'
        ),
        'search_terms': 'yield yeald yeld rendimento retorno taxa',
    },
    {
        'term': 'DY',
        'acronym': 'Dividend Yield',
        'category': 'Indicador',
        'short': 'Relação entre os dividendos/proventos e o preço do ativo.',
        'explanation': (
            'DY são as iniciais de “Dividend Yield”, expressão em inglês que '
            'pode ser traduzida como rendimento de dividendos. O indicador '
            'divide os proventos pagos em um período pelo preço da ação ou '
            'cota e costuma ser mostrado em porcentagem. O resultado muda '
            'conforme o período escolhido e o preço usado no cálculo; um DY '
            'alto pode decorrer de pagamentos extraordinários ou de uma queda '
            'no preço, e não garante pagamentos futuros.'
        ),
        'example': (
            'Se um fundo pagou R$ 1,20 por cota nos últimos 12 meses e a cota '
            'custa R$ 10, o DY histórico é 12%. Isso não significa que pagará '
            '12% novamente no próximo ano.'
        ),
        'search_terms': 'dy dividend yield dividendos fundos imobiliarios fii ação',
    },
    {
        'term': 'ROI',
        'acronym': 'Return on Investment',
        'category': 'Indicador',
        'short': 'Retorno sobre o valor investido, normalmente expresso em porcentagem.',
        'explanation': (
            'ROI são as iniciais de “Return on Investment”, em português, '
            'retorno sobre o investimento. Ele compara o ganho ou a perda '
            'com o valor inicialmente aplicado. Uma fórmula comum é '
            '(valor final − valor investido) ÷ valor investido × 100. Para '
            'que a comparação seja útil, informe o período e considere custos, '
            'impostos e inflação; o ROI simples não ajusta automaticamente '
            'esses fatores nem mostra o risco assumido.'
        ),
        'example': (
            'Se R$ 1.000 virarem R$ 1.100, o ganho bruto foi R$ 100 e o ROI '
            'bruto foi 10%. Sem informar o período, esse número não permite '
            'comparar corretamente investimentos de durações diferentes.'
        ),
        'search_terms': 'roi retorno investimento lucro rentabilidade',
    },
    {
        'term': 'USD',
        'acronym': 'United States Dollar',
        'category': 'Moeda',
        'short': 'Código internacional do dólar dos Estados Unidos.',
        'explanation': (
            'USD é o código internacional da moeda dólar dos Estados Unidos, '
            'definido pelo padrão de códigos de moedas ISO 4217. “US” '
            'identifica os Estados Unidos e “D” representa dólar. O dólar é '
            'uma moeda oficial, emitida sob a autoridade monetária dos EUA; '
            'não é uma criptomoeda. O código ajuda a distinguir essa moeda '
            'de outros dólares, como CAD (Canadá) e AUD (Austrália).'
        ),
        'example': (
            'USD/BRL indica uma cotação de dólares em reais. A taxa pode '
            'variar conforme o tipo de cotação, horário, instituição e '
            'custos da operação.'
        ),
        'search_terms': 'usd dólar dolar moeda câmbio brl',
    },
    {
        'term': 'USDT',
        'acronym': 'Tether USD₮',
        'category': 'Criptoativo',
        'short': 'Criptoativo estável que busca acompanhar o valor do dólar americano.',
        'explanation': (
            'USDT é o código de negociação do Tether (USD₮), um criptoativo '
            'do tipo stablecoin emitido pela empresa Tether. “Stablecoin” '
            'significa moeda digital projetada para tentar manter um valor '
            'estável; neste caso, a referência pretendida é o dólar americano. '
            'A paridade não é uma garantia de que cada token sempre poderá ser '
            'trocado por um dólar. USDT não é depósito bancário nem dinheiro '
            'emitido pelo governo dos EUA e envolve riscos de emissor, reservas, '
            'liquidez, custódia e da rede blockchain usada.'
        ),
        'example': (
            'Mesmo que 1 USDT seja negociado perto de US$ 1, o preço pode '
            'oscilar e a conversão para reais pode incluir variação cambial '
            'e custos.'
        ),
        'search_terms': 'usdt tether stablecoin criptomoeda cripto dólar',
    },
    {
        'term': 'CDB',
        'acronym': 'Certificado de Depósito Bancário',
        'category': 'Renda fixa',
        'short': 'Título emitido por um banco para captar dinheiro.',
        'explanation': (
            'CDB significa Certificado de Depósito Bancário. É um título de '
            'renda fixa emitido por um banco para captar recursos; ao comprá-lo, '
            'o investidor empresta dinheiro à instituição e recebe a '
            'remuneração definida na contratação. O rendimento pode ser '
            'prefixado, acompanhar um percentual do CDI ou combinar uma taxa '
            'com a inflação. O CDB tem risco de crédito do banco, embora '
            'produtos elegíveis possam contar com a garantia limitada do FGC. '
            'Prazo, liquidez e condições de resgate variam de um título para '
            'outro.'
        ),
        'example': (
            'Um CDB que paga um percentual do CDI acompanha essa referência; '
            'o valor final também depende do prazo, dos impostos e das regras '
            'de resgate.'
        ),
        'search_terms': 'cdb banco renda fixa certificado depósito bancário',
    },
    {
        'term': 'LCI / LCA',
        'acronym': 'Letra de Crédito Imobiliário / do Agronegócio',
        'category': 'Renda fixa',
        'short': 'Títulos bancários ligados aos setores imobiliário e do agronegócio.',
        'explanation': (
            'LCI significa Letra de Crédito Imobiliário e LCA significa Letra '
            'de Crédito do Agronegócio. São títulos de renda fixa emitidos por '
            'instituições financeiras para captar recursos relacionados, '
            'respectivamente, ao financiamento imobiliário e ao agronegócio. '
            'A instituição deve pagar o valor contratado conforme as regras '
            'do título; o investidor assume o risco de crédito do emissor. '
            'Em regra, os rendimentos para pessoa física são isentos de '
            'Imposto de Renda conforme a legislação vigente, mas isenção não '
            'significa ausência de risco, liquidez imediata ou rentabilidade '
            'necessariamente maior. Confira carência, vencimento e cobertura '
            'do FGC.'
        ),
        'example': (
            'Antes de aplicar, compare prazo, possibilidade de resgate e '
            'remuneração líquida. A isenção de IR não significa que o dinheiro '
            'possa ser retirado a qualquer momento.'
        ),
        'search_terms': 'lci lca letra crédito imobiliário imobiliario agronegócio agronegocio renda fixa',
    },
    {
        'term': 'CRI / CRA',
        'acronym': 'Certificado de Recebíveis Imobiliários / do Agronegócio',
        'category': 'Renda fixa',
        'short': 'Títulos de crédito privado lastreados em recebíveis.',
        'explanation': (
            'CRI significa Certificado de Recebíveis Imobiliários e CRA, '
            'Certificado de Recebíveis do Agronegócio. São títulos emitidos '
            'por companhias securitizadoras: elas reúnem direitos de receber '
            'pagamentos de operações imobiliárias ou do agronegócio e usam '
            'esses créditos como lastro para emitir os títulos. O pagamento '
            'depende dos fluxos previstos e da estrutura da operação. Em regra, '
            'os rendimentos para pessoa física são isentos de Imposto de Renda '
            'conforme a legislação vigente. CRI e CRA não têm a garantia '
            'ordinária do FGC e podem apresentar risco de inadimplência, '
            'complexidade e pouca liquidez antes do vencimento.'
        ),
        'example': (
            'A isenção de IR não elimina o risco de o devedor não pagar nem '
            'garante que você conseguirá vender o título antes do vencimento.'
        ),
        'search_terms': 'cri cra certificado recebíveis recebiveis imobiliário imobiliario agronegócio agronegocio securitização',
    },
    {
        'term': 'ON / PN',
        'acronym': 'Ação Ordinária / Ação Preferencial',
        'category': 'Renda variável',
        'short': 'Classes de ações que podem ter direitos diferentes.',
        'explanation': (
            'ON significa ação ordinária; PN significa ação preferencial. '
            'A ação ordinária costuma dar direito a voto nas assembleias da '
            'companhia. A preferencial pode oferecer prioridade no recebimento '
            'de dividendos ou no reembolso de capital, de acordo com o estatuto '
            'e a lei, e pode não dar voto nas situações comuns. “Preferencial” '
            'não quer dizer que sempre pagará dividendos ou será um investimento '
            'melhor: direitos e condições dependem da empresa e da classe da '
            'ação.'
        ),
        'example': (
            'No Brasil, os códigos de negociação frequentemente usam 3 para '
            'ações ON e 4 para PN, mas não escolha uma ação apenas pelo final '
            'do código ou por uma suposta vantagem.'
        ),
        'search_terms': 'on pn ação ordinária ordinaria preferencial voto ações bolsa',
    },
    {
        'term': 'ETF',
        'acronym': 'Exchange Traded Fund',
        'category': 'Fundo de investimento',
        'short': 'Fundo negociado na bolsa que geralmente busca acompanhar um índice.',
        'explanation': (
            'ETF vem de “Exchange Traded Fund”, isto é, fundo negociado em '
            'bolsa. O investidor compra e vende cotas durante o pregão, como '
            'acontece com ações. Muitos ETFs tentam acompanhar um índice ou '
            'uma estratégia, mas o resultado pode divergir da referência por '
            'causa de custos, composição e método de acompanhamento. Comprar '
            'uma cota não é o mesmo que comprar diretamente cada ativo da '
            'carteira, e o preço da cota pode subir ou cair.'
        ),
        'example': (
            'Um ETF de ações brasileiras pode acompanhar um índice de mercado; '
            'seus resultados variam com os ativos, custos e regras do fundo.'
        ),
        'search_terms': 'etf exchange traded fund fundo índice indice bolsa cota',
    },
    {
        'term': 'Selic',
        'acronym': 'Sistema Especial de Liquidação e de Custódia',
        'category': 'Taxa e economia',
        'short': 'A taxa básica de juros da economia brasileira.',
        'explanation': (
            'Selic significa Sistema Especial de Liquidação e de Custódia, '
            'sistema usado na negociação e liquidação de títulos públicos '
            'federais. O nome também é usado para a taxa básica de juros do '
            'Brasil. O Copom, comitê do Banco Central, define a meta da taxa; '
            'a taxa efetiva das operações de curtíssimo prazo lastreadas em '
            'títulos públicos pode diferir um pouco da meta. A Selic influencia '
            'o crédito, a atividade econômica e investimentos de renda fixa, '
            'mas não é o rendimento automático de todo produto financeiro.'
        ),
        'example': (
            'Uma mudança na meta Selic pode influenciar o custo do crédito e '
            'a remuneração de investimentos pós-fixados, mas cada produto '
            'tem suas próprias regras.'
        ),
        'search_terms': 'selic taxa básica basica juros sistema especial liquidação custódia copom',
    },
    {
        'term': 'CDI',
        'acronym': 'Certificado de Depósito Interbancário',
        'category': 'Taxa e economia',
        'short': 'Referência ligada às operações de empréstimo entre bancos.',
        'explanation': (
            'CDI significa Certificado de Depósito Interbancário, instrumento '
            'associado a operações de empréstimo de curtíssimo prazo entre '
            'instituições financeiras. No uso cotidiano dos investimentos, '
            '“CDI” costuma se referir à taxa DI, calculada a partir dessas '
            'operações e usada como referência para a renda fixa. Por isso, '
            'quando um produto promete um percentual do CDI, ele não está '
            'oferecendo uma aplicação direta nesse certificado: está usando '
            'uma taxa de referência. O retorno efetivo depende do percentual '
            'contratado, do prazo, de impostos e de custos.'
        ),
        'example': (
            'Um produto que rende 100% do CDI acompanha essa referência antes '
            'de impostos, taxas e eventuais diferenças previstas no contrato.'
        ),
        'search_terms': 'cdi certificado depósito interbancário interbancario taxa DI renda fixa',
    },
    {
        'term': 'IPCA',
        'acronym': 'Índice Nacional de Preços ao Consumidor Amplo',
        'category': 'Inflação',
        'short': 'Índice oficial usado para medir a inflação no Brasil.',
        'explanation': (
            'IPCA significa Índice Nacional de Preços ao Consumidor Amplo. '
            'Calculado pelo IBGE, mede a variação média dos preços de uma '
            'cesta de produtos e serviços consumidos por famílias cobertas '
            'pela pesquisa em diferentes regiões do país. É a referência '
            'oficial de inflação e ajuda a acompanhar a perda ou o ganho de '
            'poder de compra da moeda. Como cada família consome itens e '
            'quantidades diferentes, sua inflação pessoal pode ficar acima '
            'ou abaixo do IPCA.'
        ),
        'example': (
            'Se preços sobem, a mesma quantia de dinheiro pode comprar menos. '
            'Um investimento ligado ao IPCA pode ajudar a acompanhar a '
            'inflação, mas seu resultado depende da taxa contratada, prazo, '
            'impostos e preço de venda.'
        ),
        'search_terms': 'ipca inflação inflacao índice nacional preços consumidor amplo ibge',
    },
    {
        'term': 'Ibovespa (IBOV)',
        'acronym': 'Índice Bovespa',
        'category': 'Índice de mercado',
        'short': 'Principal indicador de desempenho de ações negociadas na B3.',
        'explanation': (
            'Ibovespa é o nome do Índice Bovespa, principal indicador de '
            'desempenho das ações e units mais negociadas e representativas '
            'da B3 segundo critérios da própria bolsa. IBOV é um código '
            'frequentemente usado para identificar o índice em plataformas; '
            'não é uma sigla com significado separado. A carteira do índice '
            'é teórica e revisada periodicamente. Sua variação resume o '
            'desempenho dessa carteira, não de todas as empresas do país nem '
            'de cada investidor.'
        ),
        'example': (
            'Quando se diz que o Ibovespa subiu, isso descreve a variação do '
            'índice no período; não significa que todas as ações subiram.'
        ),
        'search_terms': 'ibovespa ibov índice indice bolsa ações b3 carteira teórica teorica',
    },
    {
        'term': 'B3',
        'acronym': 'Brasil, Bolsa, Balcão',
        'category': 'Instituição',
        'short': 'Empresa que administra a bolsa de valores e outros mercados no Brasil.',
        'explanation': (
            'B3 é o nome da empresa brasileira cuja marca representa '
            '“Brasil, Bolsa, Balcão”. Ela administra mercados e infraestrutura '
            'para negociação, registro, compensação, liquidação e custódia de '
            'diversos ativos e contratos. É na B3 que são negociados, por '
            'exemplo, ações e contratos futuros. A bolsa fornece o ambiente e '
            'as regras do mercado, mas não garante lucro nem elimina o risco '
            'dos investimentos.'
        ),
        'example': (
            'Uma ação listada na B3 pode ser comprada ou vendida por meio de '
            'uma corretora, seguindo as regras de negociação e liquidação.'
        ),
        'search_terms': 'b3 brasil bolsa balcão balcao bolsa de valores ações contratos',
    },
    {
        'term': 'CVM',
        'acronym': 'Comissão de Valores Mobiliários',
        'category': 'Instituição',
        'short': 'Autarquia que regula e fiscaliza o mercado de valores mobiliários.',
        'explanation': (
            'CVM significa Comissão de Valores Mobiliários. É uma autarquia '
            'federal que regula, desenvolve e fiscaliza o mercado de valores '
            'mobiliários no Brasil, incluindo companhias abertas, ofertas '
            'públicas, fundos e participantes sujeitos à sua competência. '
            'A CVM pode exigir informações e apurar irregularidades, mas não '
            'escolhe investimentos para o público, não garante rentabilidade '
            'e não elimina a possibilidade de perdas.'
        ),
        'example': (
            'Antes de investir em um fundo, é possível consultar informações '
            'e documentos públicos relacionados a ele nos canais oficiais.'
        ),
        'search_terms': 'cvm comissão valores mobiliários mobiliarios regulador fiscalização fiscaliza',
    },
    {
        'term': 'Bacen / BC',
        'acronym': 'Banco Central do Brasil',
        'category': 'Instituição',
        'short': 'Autoridade responsável por funções centrais do sistema financeiro e da política monetária.',
        'explanation': (
            'BC é a abreviação de Banco Central; Bacen é outra forma comum de '
            'se referir ao Banco Central do Brasil. É uma autarquia federal '
            'que executa a política monetária, trabalha para manter a '
            'estabilidade de preços e regula ou supervisiona instituições '
            'financeiras dentro de suas atribuições. Também atua em áreas como '
            'circulação de moeda e funcionamento do sistema de pagamentos. '
            'Não é um banco comercial onde se abre uma conta para uso diário.'
        ),
        'example': (
            'O Banco Central publica informações econômicas e mantém '
            'ferramentas oficiais, como o sistema Registrato para consultar '
            'relacionamentos financeiros.'
        ),
        'search_terms': 'bacen bc banco central autoridade monetária monetaria sistema financeiro',
    },
    {
        'term': 'Copom',
        'acronym': 'Comitê de Política Monetária',
        'category': 'Instituição',
        'short': 'Comitê do Banco Central que define a meta da taxa Selic.',
        'explanation': (
            'Copom são as iniciais de Comitê de Política Monetária, órgão do '
            'Banco Central do Brasil. Em reuniões programadas, seus membros '
            'avaliam dados e perspectivas econômicas e decidem se mantêm, '
            'elevam ou reduzem a meta da taxa Selic. A decisão busca conduzir '
            'a inflação à meta definida pelo Conselho Monetário Nacional. '
            'Mudanças na Selic influenciam a economia com defasagem e não '
            'alteram todos os investimentos da mesma maneira.'
        ),
        'example': (
            'Depois de uma decisão do Copom, produtos financeiros não mudam '
            'todos da mesma forma ou no mesmo instante.'
        ),
        'search_terms': 'copom comitê comite política monetária monetaria selic banco central juros',
    },
    {
        'term': 'FGC',
        'acronym': 'Fundo Garantidor de Créditos',
        'category': 'Garantia',
        'short': 'Associação privada que oferece garantia limitada para determinados créditos.',
        'explanation': (
            'FGC significa Fundo Garantidor de Créditos. É uma associação '
            'privada mantida por instituições financeiras participantes, e '
            'não um seguro público do governo. Pelas regras da garantia '
            'ordinária, alguns créditos elegíveis — como depósitos e certos '
            'CDBs, LCIs e LCAs — podem ser cobertos até R$ 250 mil por CPF ou '
            'CNPJ por instituição ou conglomerado financeiro. Há ainda um '
            'limite global de R$ 1 milhão em garantias pagas por pessoa em '
            'cada período de quatro anos. CRI, CRA, ações, cotas de fundos e '
            'títulos públicos não estão cobertos pela garantia ordinária. '
            'Consulte a lista de produtos e as regras vigentes do FGC.'
        ),
        'example': (
            'O limite considera o valor coberto segundo as regras do FGC, '
            'incluindo principal e rendimentos elegíveis. Confira a instituição, '
            'o produto e as condições nos canais oficiais; a cobertura não '
            'elimina todo risco nem garante pagamento imediato.'
        ),
        'search_terms': 'fgc fundo garantidor créditos creditos garantia cdb lci lca limite 250 mil',
    },
    {
        'term': 'Índice futuro',
        'acronym': 'Contrato futuro de índice de ações',
        'category': 'Derivativo',
        'short': 'Contrato negociado hoje cujo valor acompanha um índice de ações em uma data futura.',
        'explanation': (
            '“Índice futuro” é o nome usual de um contrato futuro cujo ativo '
            'de referência é um índice de ações, como o Ibovespa. É um '
            'derivativo padronizado negociado na B3: duas partes assumem '
            'posições opostas e o valor do contrato varia conforme o preço '
            'futuro negociado. O preço incorpora condições de mercado, como '
            'juros e dividendos esperados, e não é uma previsão garantida do '
            'Ibovespa à vista. Comprar o contrato não significa possuir as '
            'ações que compõem o índice.'
        ),
        'example': (
            'O mini índice, conhecido pelo código WIN, permite negociar uma '
            'exposição ligada ao Ibovespa futuro em tamanho menor que o '
            'contrato cheio. Seu preço pode subir ou cair rapidamente.'
        ),
        'search_terms': 'índice futuro indice futuro ibov futuro mini índice mini indice win derivativo',
    },
    {
        'term': 'Contrato futuro',
        'acronym': 'Derivativo padronizado com vencimento futuro',
        'category': 'Derivativo',
        'short': 'Acordo padronizado para negociar a variação de um ativo ou referência em data futura.',
        'explanation': (
            'Um contrato futuro é um derivativo padronizado negociado hoje '
            'com vencimento e regras definidos, como tamanho, ativo de '
            'referência e forma de liquidação. O comprador e o vendedor ficam '
            'expostos a movimentos opostos no preço. Normalmente não se paga '
            'todo o valor nocional do contrato ao abrir a posição; a corretora '
            'pode exigir margem de garantia, que funciona como caução e não '
            'como limite máximo de perda. Há ajustes diários que creditam ou '
            'debitam os resultados. Esse mecanismo cria alavancagem: uma '
            'variação pequena do ativo pode causar grande perda proporcional '
            'à margem, e a perda pode superar o valor depositado.'
        ),
        'example': (
            'Se o preço se mover contra sua posição, o ajuste diário pode '
            'retirar dinheiro da conta e a corretora pode exigir mais margem '
            'ou encerrar a posição. Confira custos, vencimento, liquidação e '
            'regras do contrato antes de operar.'
        ),
        'search_terms': 'contrato futuro futuros mini dólar dolar wdo índice indice margem garantia ajuste diário diario alavancagem vencimento',
    },
]
