BOOK_RECOMMENDATIONS = [
    {
        'title': 'A Psicologia Financeira',
        'author': 'Morgan Housel',
        'description': (
            'Reflexões sobre como hábitos, emoções e experiências '
            'influenciam as decisões com dinheiro.'
        ),
        'image': 'images/books/psychology.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=A+Psicologia+Financeira+ebook'
        ),
    },
    {
        'title': 'Me Poupe!',
        'author': 'Nathalia Arcuri',
        'description': (
            'Uma introdução prática à organização financeira e aos primeiros '
            'passos para cuidar do dinheiro.'
        ),
        'image': 'images/books/me-poupe.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=Me+Poupe+Nathalia+Arcuri+ebook'
        ),
    },
    {
        'title': 'Dinheiro: os segredos de quem tem',
        'author': 'Gustavo Cerbasi',
        'description': (
            'Conceitos de planejamento financeiro pessoal e construção de '
            'objetivos ao longo do tempo.'
        ),
        'image': 'images/books/dinheiro-cerbasi.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=Dinheiro+os+segredos+de+quem+tem+ebook'
        ),
    },
    {
        'title': 'Os Segredos da Mente Milionária',
        'author': 'T. Harv Eker',
        'description': (
            'Apresenta ideias sobre crenças e hábitos relacionados ao '
            'dinheiro; leia de forma crítica, pois experiências e resultados '
            'variam e o livro não garante riqueza.'
        ),
        'image': 'images/books/mente-milionaria-cover.png',
        'is_official_cover': True,
        'search_url': (
            'https://www.amazon.com.br/s?k=Os+Segredos+da+Mente+Milionaria+ebook'
        ),
    },
    {
        'title': 'Pai Rico, Pai Pobre',
        'author': 'Robert T. Kiyosaki',
        'description': (
            'Apresenta conceitos e opiniões sobre educação financeira e '
            'construção de patrimônio; avalie criticamente os exemplos e '
            'compare-os com fontes independentes.'
        ),
        'image': 'images/books/pai-rico-pai-pobre.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=Pai+Rico+Pai+Pobre+ebook'
        ),
    },
    {
        'title': 'Do Mil ao Milhão: Sem Cortar o Cafezinho!',
        'author': 'Thiago Nigro (Primo Rico)',
        'description': (
            'Aborda organização, poupança e investimentos a partir da '
            'proposta do autor; não representa promessa de retorno.'
        ),
        'image': 'images/books/do-mil-ao-milhao.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=Do+Mil+ao+Milhao+Thiago+Nigro+ebook'
        ),
    },
    {
        'title': 'O Investidor Inteligente',
        'author': 'Benjamin Graham',
        'description': (
            'Clássico sobre princípios de análise e comportamento do '
            'investidor. Considere que regras, produtos e mercados mudam '
            'com o tempo.'
        ),
        'image': 'images/books/investidor-inteligente.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=O+Investidor+Inteligente+Benjamin+Graham+ebook'
        ),
    },
    {
        'title': 'O Investidor em Ações de Dividendos',
        'author': '',
        'description': (
            'Leitura sobre estratégias voltadas a ações que distribuem '
            'dividendos. Distribuições e resultados futuros não são '
            'garantidos; confira autoria e edição na busca.'
        ),
        'image': 'images/books/acoes-dividendos.svg',
        'search_url': (
            'https://www.amazon.com.br/s?k=O+Investidor+em+Acoes+de+Dividendos+ebook'
        ),
    },
    {
        'title': 'O Rei dos Dividendos',
        'author': 'Luiz Barsi Filho',
        'description': (
            'A trajetória de Luiz Barsi e suas ideias sobre investimento em '
            'ações. É um relato e uma perspectiva pessoal, não uma promessa '
            'de resultados nem uma recomendação para repetir sua estratégia.'
        ),
        'image': 'images/books/rei-dos-dividendos-cover.png',
        'is_official_cover': True,
        'search_url': (
            'https://www.amazon.com.br/s?k=O+Rei+dos+Dividendos+Luiz+Barsi+ebook'
        ),
    },
]


TRILHAS = [
    {
        'slug': 'inflacao',
        'number': '01',
        'title': 'Seu dinheiro diante da inflação',
        'intro': (
            'Entenda por que os preços mudam e como acompanhar o que acontece '
            'com seu orçamento.'
        ),
        'lessons': [
            {
                'title': 'Inflação no dia a dia',
                'image': 'images/lessons/inflation.svg',
                'image_alt': 'Ilustração de preços e poder de compra',
                'body': (
                    'Inflação é o aumento dos preços de vários produtos e '
                    'serviços ao longo do tempo. Quando isso acontece, o '
                    'dinheiro perde poder de compra: com a mesma quantia, '
                    'pode ser possível comprar menos. Para acompanhar esse '
                    'movimento, existem índices de preços, como o IPCA.'
                ),
                'sections': [
                    {
                        'title': 'O que é inflação?',
                        'body': (
                            'Inflação não significa que todos os preços sobem '
                            'ao mesmo tempo ou na mesma proporção. É uma medida '
                            'da variação média dos preços de um conjunto de '
                            'bens e serviços. Por isso, a inflação que cada '
                            'família sente no orçamento pode ser diferente: '
                            'ela depende do que consome, de onde mora e do '
                            'peso de cada despesa.'
                        ),
                    },
                    {
                        'title': 'O que o IPCA mede?',
                        'body': (
                            'O IPCA — Índice Nacional de Preços ao Consumidor '
                            'Amplo — é calculado pelo IBGE e acompanha, mês a '
                            'mês, a variação de preços de uma cesta de produtos '
                            'e serviços consumidos pelas famílias. Ele é a '
                            'principal referência da inflação oficial do país '
                            'e do sistema de metas de inflação. O IPCA não é '
                            'a inflação de cada pessoa: é um indicador médio, '
                            'que pode ficar acima ou abaixo da mudança nos '
                            'gastos da sua casa.'
                        ),
                    },
                    {
                        'title': 'E a taxa Selic?',
                        'body': (
                            'A Selic não mede a inflação. É a taxa básica de '
                            'juros da economia; sua meta é definida pelo Copom, '
                            'do Banco Central. Ela influencia outras taxas de '
                            'juros, o crédito e as decisões de consumo e '
                            'investimento. O Banco Central pode elevá-la para '
                            'ajudar a reduzir pressões inflacionárias ou '
                            'reduzi-la quando busca estimular a atividade '
                            'econômica. Esses efeitos levam tempo e não fazem '
                            'os preços mudarem automaticamente.'
                        ),
                    },
                ],
                'activity': (
                    'Escolha três despesas frequentes e anote seus valores '
                    'hoje e daqui a um mês. Depois, consulte a variação do '
                    'IPCA no site do IBGE e a meta Selic no Banco Central. '
                    'O que mudou no seu orçamento? Lembre-se: seus gastos '
                    'podem variar de forma diferente do IPCA, e Selic é uma '
                    'taxa de juros, não um índice de preços.'
                ),
                'source_label': 'IBGE: inflação e IPCA',
                'source_url': 'https://www.ibge.gov.br/explica/inflacao.php',
                'related_sources': [
                    {
                        'label': 'Banco Central: taxa Selic',
                        'url': 'https://www.bcb.gov.br/controleinflacao/taxaselic',
                    },
                    {
                        'label': 'Banco Central: controle da inflação',
                        'url': 'https://www.bcb.gov.br/controleinflacao',
                    },
                ],
            },
            {
                'title': 'O que seu dinheiro consegue comprar?',
                'image': 'images/lessons/inflation.svg',
                'image_alt': 'Ilustração da mudança do poder de compra',
                'body': (
                    'Ver o saldo aumentar não conta a história toda. Também '
                    'é importante observar se, depois da alta dos preços, '
                    'esse dinheiro ainda compra a mesma quantidade de coisas.'
                ),
                'sections': [
                    {
                        'title': 'Rendimento nominal',
                        'body': (
                            'É o aumento mostrado em reais, antes de descontar '
                            'a inflação. Por exemplo: R$ 100 que passam a '
                            'R$ 105 tiveram um rendimento nominal de 5%.'
                        ),
                    },
                    {
                        'title': 'Rendimento real',
                        'body': (
                            'É quanto o poder de compra mudou depois de '
                            'considerar a inflação. Se, no mesmo período, os '
                            'preços subiram 4%, aqueles R$ 105 compram só um '
                            'pouco mais do que os R$ 100 compravam antes. O '
                            'ganho real fica perto de 1%, antes de impostos '
                            'e outros custos. Se os preços subirem mais do '
                            'que o saldo, o poder de compra diminui.'
                        ),
                    },
                    {
                        'title': 'Compare períodos iguais',
                        'body': (
                            'Para fazer essa comparação, use o rendimento e '
                            'a inflação do mesmo intervalo. Depois considere '
                            'impostos, tarifas e condições de resgate: eles '
                            'podem reduzir o valor que fica disponível.'
                        ),
                    },
                ],
                'activity': (
                    'No exemplo, os R$ 100 viraram R$ 105 e os preços subiram '
                    '4%. O saldo cresceu 5% em reais, mas o poder de compra '
                    'cresceu perto de 1%, antes de impostos e custos. Ao '
                    'analisar uma aplicação, procure o rendimento do período, '
                    'a inflação correspondente e os descontos aplicáveis.'
                ),
                'source_label': 'IBGE: inflação e IPCA',
                'source_url': 'https://www.ibge.gov.br/explica/inflacao.php',
                'related_sources': [
                    {
                        'label': 'CVM: materiais de educação do investidor',
                        'url': 'https://www.gov.br/investidor/pt-br/educacional',
                    },
                ],
            },
            {
                'title': 'Organize o orçamento por prioridades',
                'image': 'images/lessons/budget.svg',
                'image_alt': 'Ilustração de um orçamento organizado por categorias',
                'body': (
                    'Comece anotando quanto entra e quais despesas precisam '
                    'ser pagas. Separe o que é essencial, como moradia, '
                    'alimentação, transporte e saúde, de outros gastos e '
                    'objetivos. Definir prioridades ajuda a decidir o que '
                    'precisa ser pago primeiro e o que pode esperar. Se a '
                    'renda variar, observe mais de um mês antes de decidir '
                    'quanto pode guardar.'
                ),
                'activity': (
                    'Anote quanto recebeu e pagou neste mês. Faça uma lista '
                    'das despesas e marque suas prioridades: o que é essencial, '
                    'o que é importante para você e o que pode esperar. Depois '
                    'de considerar as contas e necessidades, veja se há um '
                    'valor que cabe guardar sem comprometer despesas importantes.'
                ),
                'source_label': 'Banco Central: cidadania financeira',
                'source_url': 'https://www.bcb.gov.br/cidadaniafinanceira',
            },
        ],
    },
    {
        'slug': 'reserva',
        'number': '02',
        'title': 'Reserva para imprevistos',
        'intro': (
            'Planeje como lidar com despesas inesperadas sem confundir reserva '
            'com dinheiro para objetivos de longo prazo.'
        ),
        'lessons': [
            {
                'title': 'Conheça seus gastos essenciais',
                'image': 'images/lessons/budget.svg',
                'image_alt': 'Ilustração de despesas essenciais organizadas',
                'body': (
                    'Uma reserva começa pelo entendimento das despesas '
                    'necessárias e de como sua renda pode variar. Não existe '
                    'um valor único que sirva para todas as pessoas ou '
                    'famílias.'
                ),
                'activity': (
                    'Liste moradia, alimentação, transporte, saúde e outras '
                    'despesas necessárias. Identifique quais podem mudar de '
                    'um mês para outro.'
                ),
                'source_label': 'Banco Central: cidadania financeira',
                'source_url': 'https://www.bcb.gov.br/cidadaniafinanceira',
            },
            {
                'title': 'Comece com uma meta possível',
                'image': 'images/lessons/reserve.svg',
                'image_alt': 'Ilustração de uma reserva financeira sendo construída',
                'body': (
                    'Você pode definir pequenas etapas compatíveis com sua '
                    'realidade e rever a meta quando sua renda mudar. Evite '
                    'assumir dívidas ou deixar de pagar despesas essenciais '
                    'para cumprir uma meta de poupança.'
                ),
                'activity': (
                    'Escolha uma primeira meta que caiba no seu orçamento e '
                    'uma frequência que você consiga acompanhar.'
                ),
                'source_label': 'CVM: materiais de educação do investidor',
                'source_url': 'https://www.gov.br/investidor/pt-br/educacional',
            },
            {
                'title': 'Acesso e estabilidade importam',
                'image': 'images/lessons/reserve.svg',
                'image_alt': 'Ilustração de uma reserva disponível para imprevistos',
                'body': (
                    'Para imprevistos, pense em quando precisaria acessar o '
                    'dinheiro e se o valor pode variar. Algumas aplicações '
                    'têm prazo, oscilação de preço, regras de resgate ou '
                    'carência. Leia as condições antes de aplicar.'
                ),
                'activity': (
                    'Ao estudar uma opção, procure os prazos de resgate, '
                    'custos, riscos e condições para retirar o dinheiro.'
                ),
                'source_label': 'CVM: materiais de educação do investidor',
                'source_url': 'https://www.gov.br/investidor/pt-br/educacional',
            },
        ],
    },
    {
        'slug': 'opcoes',
        'number': '03',
        'title': 'Conheça diferentes investimentos',
        'intro': (
            'Aprenda a fazer perguntas sobre risco, prazo, liquidez e custos. '
            'Nenhuma opção é adequada para todo mundo.'
        ),
        'lessons': [
            {
                'title': 'Juros compostos: juros sobre juros',
                'image': 'images/lessons/fixed-income.svg',
                'image_alt': 'Ilustração de um investimento de renda fixa',
                'body': (
                    'Nos juros compostos, cada novo cálculo considera o valor '
                    'acumulado até aquele momento. Assim, os juros de um '
                    'período também podem gerar juros nos períodos seguintes. '
                    'O mesmo princípio pode aumentar o custo de uma dívida.'
                ),
                'sections': [
                    {
                        'title': 'Veja como o valor cresce',
                        'body': (
                            'Imagine R$ 100 rendendo 10% ao ano, sem novos '
                            'depósitos. No primeiro ano, são R$ 10 de juros e '
                            'o saldo chega a R$ 110. No segundo, os 10% são '
                            'calculados sobre R$ 110: mais R$ 11, totalizando '
                            'R$ 121. No terceiro, são R$ 12,10 de juros e o '
                            'saldo chega a R$ 133,10. É um exemplo didático, '
                            'com taxa fixa e sem impostos, custos ou inflação.'
                        ),
                    },
                    {
                        'title': 'Juros simples e compostos',
                        'body': (
                            'Nos juros simples, os 10% seriam sempre calculados '
                            'sobre os R$ 100 iniciais: R$ 10 por ano, ou R$ 130 '
                            'ao fim de três anos. Nos juros compostos, o total '
                            'do exemplo é R$ 133,10, porque os juros de cada '
                            'ano também entram na base do cálculo seguinte.'
                        ),
                    },
                    {
                        'title': 'A fórmula e o que observar',
                        'body': (
                            'Uma fórmula para esse exemplo é M = C × (1 + i)^t: '
                            'M é o montante final, C é o valor inicial, i é a '
                            'taxa por período em forma decimal e t é o número '
                            'de períodos. A taxa e o tempo precisam usar a '
                            'mesma unidade, como taxa anual e número de anos. '
                            'Na vida real, depósitos, retiradas, taxas '
                            'variáveis, impostos, custos e inflação mudam o '
                            'resultado. Rentabilidade passada não garante '
                            'retorno futuro.'
                        ),
                    },
                    {
                        'title': 'Também pode acontecer nas dívidas',
                        'body': (
                            'Quando juros são incorporados a uma dívida, novos '
                            'juros podem incidir sobre o saldo maior. Antes de '
                            'contratar crédito, confira o Custo Efetivo Total '
                            '(CET), as taxas, o prazo e o valor total a pagar. '
                            'Compare as condições e procure orientação se '
                            'precisar.'
                        ),
                    },
                ],
                'activity': (
                    'Use a Calculadora do Cidadão do Banco Central para '
                    'simular um valor fictício por três períodos, com uma '
                    'taxa hipotética. Observe que a simulação não prevê '
                    'rendimentos reais nem considera automaticamente todas '
                    'as condições de um produto financeiro.'
                ),
                'source_label': 'Banco Central: Calculadora do Cidadão',
                'source_url': 'https://www.bcb.gov.br/meubc/calculadoradocidadao',
                'related_sources': [
                    {
                        'label': 'CVM: materiais de educação do investidor',
                        'url': 'https://www.gov.br/investidor/pt-br/educacional',
                    },
                ],
            },
            {
                'title': 'CDB',
                'image': 'images/lessons/fixed-income.svg',
                'image_alt': 'Ilustração de um investimento de renda fixa',
                'body': (
                    'CDB é um título emitido por uma instituição financeira. '
                    'As condições de remuneração, vencimento, liquidez e risco '
                    'variam de um produto para outro. A cobertura do FGC '
                    'depende do produto, da instituição e das regras vigentes; '
                    'não é garantia de rentabilidade nem elimina todos os '
                    'riscos.'
                ),
                'activity': (
                    'Compare emissor, prazo, possibilidade de resgate, custos '
                    'e condições de cobertura antes de avaliar um CDB.'
                ),
                'source_label': 'FGC: regras e produtos cobertos',
                'source_url': 'https://www.fgc.org.br/garantia-fgc',
            },
            {
                'title': 'Tesouro IPCA+',
                'image': 'images/lessons/fixed-income.svg',
                'image_alt': 'Ilustração de um título público ligado à inflação',
                'body': (
                    'Esse título público tem remuneração vinculada à variação '
                    'do IPCA mais uma taxa definida na compra, conforme as '
                    'condições do título. Se vendido antes do vencimento, o '
                    'preço pode oscilar e o resultado pode ser diferente do '
                    'esperado para manter até o vencimento. Há impostos e '
                    'regras de resgate.'
                ),
                'activity': (
                    'Leia como funcionam preço, vencimento e venda antecipada '
                    'antes de comparar esse título com outros.'
                ),
                'source_label': 'Tesouro Direto: conheça os títulos',
                'source_url': 'https://www.tesourodireto.com.br/',
            },
            {
                'title': 'Fundos de investimento',
                'image': 'images/lessons/funds.svg',
                'image_alt': 'Ilustração de uma carteira diversificada de investimentos',
                'body': (
                    'Um fundo reúne recursos de diferentes investidores e '
                    'segue uma política de investimento. Riscos, ativos, '
                    'custos, prazo para resgate e possíveis oscilações '
                    'dependem do fundo. A diversificação não elimina perdas.'
                ),
                'activity': (
                    'Procure a política de investimento, os riscos, as taxas e '
                    'o prazo de resgate descritos nos documentos do fundo.'
                ),
                'source_label': 'CVM: materiais de educação do investidor',
                'source_url': 'https://www.gov.br/investidor/pt-br/educacional',
            },
            {
                'title': 'Dólar e exposição cambial',
                'image': 'images/lessons/currency.svg',
                'image_alt': 'Ilustração da conversão entre reais e dólares',
                'body': (
                    'O câmbio varia e pode subir ou cair. Ter exposição ao '
                    'dólar não significa proteção garantida contra a inflação '
                    'brasileira: o resultado também depende do preço de compra, '
                    'do período e dos custos. Moeda estrangeira pode perder '
                    'valor em reais.'
                ),
                'activity': (
                    'Ao ver uma oferta ligada ao dólar, pergunte como o '
                    'produto acompanha o câmbio e quais custos e riscos se '
                    'aplicam.'
                ),
                'source_label': 'CVM: materiais de educação do investidor',
                'source_url': 'https://www.gov.br/investidor/pt-br/educacional',
            },
            {
                'title': 'Bitcoin e criptoativos',
                'image': 'images/lessons/crypto.svg',
                'image_alt': 'Ilustração de um criptoativo e sua oscilação de preço',
                'body': (
                    'Criptoativos podem apresentar grandes oscilações de '
                    'preço e riscos de custódia, fraude e perda de acesso. '
                    'Não têm rendimento garantido e não substituem '
                    'automaticamente uma reserva para imprevistos. Pesquise '
                    'como funciona a oferta e desconfie de promessa de lucro '
                    'certo.'
                ),
                'activity': (
                    'Antes de considerar um criptoativo, identifique quem '
                    'oferece o serviço, como a custódia funciona e o que '
                    'poderia acontecer se você perdesse todo o valor.'
                ),
                'source_label': 'CVM: materiais de educação do investidor',
                'source_url': 'https://www.gov.br/investidor/pt-br/educacional',
            },
        ],
    },
]
