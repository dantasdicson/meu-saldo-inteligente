# Base de contexto — Meu Saldo Inteligente

Este documento é a referência de contexto para planejar, implementar, testar e relatar o projeto. Deve ser atualizado quando o escopo, as decisões técnicas ou os resultados da atividade extensionista mudarem. As informações estão separadas entre contexto informado, estado verificável do software e atividades ainda planejadas, para não apresentar planos como resultados.

O roteiro de entrevistas, questionário e registro fotográfico está em [`GUIA_NECESSIDADES_PROJETO.pdf`](GUIA_NECESSIDADES_PROJETO.pdf); a versão HTML editável e a captura de referência também estão nesta pasta.
O checklist para preparar, executar e documentar o teste com a comunidade está em [`CHECKLIST_EXECUCAO_COMUNIDADE.pdf`](CHECKLIST_EXECUCAO_COMUNIDADE.pdf), com versão editável em HTML.

## 1. Identificação

- **Nome oficial do produto:** Meu Saldo Inteligente
- **Título do projeto extensionista:** Educação financeira digital para trabalhadores
- **Instituição e curso:** UFBRA — Engenharia e TI
- **ODS relacionados:** ODS 8 — Trabalho Decente e Crescimento Econômico; ODS 12 — Consumo e Produção Responsáveis
- **Público direto previsto para a ação extensionista:** 10 a 20 trabalhadores da comunidade local
- **Público da ferramenta:** comunidade em geral, com conteúdos de educação financeira; os recursos de gestão de caixa poderão ser adaptados ao perfil profissional informado pelo usuário
- **Território de referência:** comunidades das Rocas e da Praia do Meio, em Natal/RN
- **Orçamento previsto:** custo zero, com ferramentas gratuitas e de código aberto
- **Referência normativa indicada no relatório:** Resolução CNE/CES nº 7, de 18 de dezembro de 2018

## 2. Contexto e problema

O Meu Saldo Inteligente é um projeto de educação financeira voltado à comunidade em geral. A ferramenta combina trilhas de conhecimento financeiro, acessíveis a diferentes pessoas, com recursos para organizar o caixa de uma atividade profissional. No módulo de caixa, o usuário poderá informar seu perfil profissional; entre os perfis previstos está o de motorista de aplicativo, com necessidades próprias, como registrar ganhos de corridas e gastos com combustível e manutenção.

O problema de referência informado no relatório é a dificuldade de separar finanças pessoais e profissionais e controlar o fluxo de caixa diário. Esse diagnóstico é o ponto de partida do projeto. Ao documentar a investigação e os resultados, distinguir o que foi observado ou relatado pelos participantes do que ainda é uma hipótese; não atribuir à comunidade uma necessidade que não tenha sido confirmada por escuta ou evidência de campo.

## 3. Objetivo e princípios da solução

Desenvolver e avaliar uma aplicação web simples, responsiva e mobile-first que ofereça educação financeira à comunidade por meio de trilhas de conhecimento e recursos de organização financeira. No módulo de caixa, usuários poderão informar seu perfil profissional para orientar o registro de ganhos, gastos e necessidades da atividade, incluindo o perfil de motorista de aplicativo. A ferramenta deve complementar a atividade extensionista, não substituir a escuta, a orientação e a participação da comunidade.

Princípios para as decisões de produto:

- linguagem direta, acolhedora e sem jargão financeiro;
- telas e controles adequados ao uso em smartphones, inclusive em condições de conectividade limitada;
- registro rápido, valores em reais e distinção visível entre entradas e gastos;
- transparência nos cálculos e nas limitações do protótipo;
- coleta mínima de informações, com cuidado para não expor dados financeiros pessoais;
- trilhas e linguagem acessíveis ao público geral, com validação junto à comunidade;
- recursos de caixa coerentes com o perfil profissional informado, sem presumir que toda pessoa usuária seja motorista de aplicativo.

## 4. Escopo funcional

### Núcleo da solução

1. **Painel de caixa diário:** permitir registrar entradas, ganhos e despesas de trabalho, e mostrar totais e saldo líquido do dia. Os tipos de atividade e exemplos devem acompanhar o perfil profissional escolhido pelo usuário.
2. **Caixinha de reserva:** permitir organizar uma reserva conforme a atividade e o perfil informados. Para motoristas de aplicativo, exemplos incluem óleo, pneus e imprevistos do veículo; para outros perfis, os exemplos devem ser adequados ao uso. A regra de contribuição, inclusive eventual percentual, deve ser definida e validada com os usuários, não presumida.
3. **Trilhas de conhecimento financeiro:** apresentar conteúdos curtos de educação financeira e consumo consciente acessíveis à comunidade em geral; sempre que pertinente, incluir conteúdos contextualizados à atividade profissional e ao perfil escolhido.

### Evoluções possíveis

Edição e exclusão de lançamentos, consulta por período e relatórios podem ser desenvolvidos conforme a prioridade acadêmica e o retorno dos participantes. Cada evolução deve preservar a simplicidade e ser validada antes de ampliar o escopo.

## 5. Alinhamento técnico

O relatório de contexto descreve uma solução de interface com HTML, CSS e JavaScript. O projeto de software iniciado para este trabalho usa **Django** no servidor e no processamento dos dados, **templates HTML**, **CSS modular** e **SQLite** no desenvolvimento local. Portanto, HTML e CSS seguem compondo a experiência web, enquanto Django fornece a estrutura da aplicação e a persistência; JavaScript ainda pode ser incorporado quando houver uma necessidade concreta de interação no navegador.

Essa escolha representa uma implementação web baseada em Django, e não uma aplicação exclusivamente estática em JavaScript. Se a atividade ou a tutoria exigir estritamente a pilha descrita no relatório, confirmar essa decisão antes de avançar e registrar qualquer ajuste no escopo.

## 6. Etapas extensionistas e situação

| Etapa | Foco | Situação de contexto |
|---|---|---|
| 1. Introdução ao projeto extensionista | Extensão universitária, integração curricular e ODS | Etapa anterior à implementação conforme o encadeamento informado. Evidências ou datas não foram fornecidas neste documento. |
| 2. Investigação da comunidade | Perfil e necessidades da comunidade participante; pesquisa de campo e autorização de visita | Investigação prevista no relatório. Instrumentos, autorizações, dados e evidências ainda precisam ser registrados conforme forem disponibilizados. |
| 3. Análise e diagnóstico | Analisar a investigação e caracterizar o problema | O problema de referência foi informado. Não há neste documento dados de campo que permitam afirmar como ele foi validado. |
| 4. Solução — concepção | Definir uma resposta viável e adequada | Em andamento no contexto atual do projeto; a interface e o fluxo inicial estão sendo desenvolvidos. |
| 5. Solução — desenvolvimento e validação | Construir, testar e ajustar a solução com participação | Implementação em andamento. A validação com o público não deve ser considerada concluída até que ocorram testes e seus resultados sejam registrados. |
| 6. Resultados | Avaliar adesão, percepção de controle financeiro e usabilidade | Etapa futura; métricas e instrumentos precisam ser preparados e aplicados. |
| 7. Apresentação e reflexão | Analisar impactos, limites e aprendizados e apresentar o trabalho | Etapa futura; será elaborada com base em resultados efetivamente obtidos. |

O responsável pelo trabalho informou que algumas partes do percurso já foram realizadas e que o projeto está na fase de implementação. Como não foram fornecidas datas ou comprovações de cada etapa, a tabela não presume atividades específicas como concluídas.

## 7. Estado verificável do software

Na versão atual registrada neste projeto, já existem:

- aplicação Django com páginas de cadastro, login, painel e trilhas financeiras mobile-first;
- cadastro solicita nome completo, nome de usuário, senha e escolha de vínculo de trabalho; também oferece faixa de renda mensal pessoal opcional, sem solicitar valor exato;
- dados de identidade e senha usam o modelo `User` da autenticação do Django; o modelo local `UserProfile`, ligado individualmente a `User`, armazena nome completo e perfil de uso;
- nome e perfil de uso podem ser alterados pela pessoa usuária após o cadastro;
- alteração do perfil de uso pelo próprio usuário após o cadastro;
- personalização dos exemplos de lançamentos e da caixinha de acordo com o perfil escolhido, com conteúdos gerais para organização pessoal e textos específicos para motoristas de aplicativo;
- cadastro de lançamentos de entrada e saída associados à conta autenticada;
- persistência local em SQLite, com dados de caixa e reservas filtrados pela conta autenticada;
- totais de entradas, gastos e saldo líquido dos lançamentos do dia;
- registro manual de valores separados na caixinha, com totais do dia e acumulado, sem contabilizá-los como despesas ou alterar o lucro líquido;
- simulador educativo de aposentadoria que compara a meta de renda mensal com a taxa observada do Tesouro Selic 2031 e com proventos pagos em 12 meses de ações/FIIs selecionados, usando cotações atuais; valores brutos, sem garantia, recomendação ou projeção de prazo de acumulação;
- painel opcional de cotações USD/BRL, Ibovespa, EUR/BRL, JPY/BRL, PETR4, ITUB4, VALE3, HASH11, MXRF11 e HGLG11 via brapi.dev, com cache de 15 minutos e mini gráficos históricos; requer chave de API configurada no ambiente. No plano gratuito, consulta ativos individualmente e informa dados indisponíveis conforme a cobertura contratada; câmbio usa a PTAX diária;
- histórico diário e validação para impedir valores iguais ou inferiores a zero;
- configuração em português do Brasil e fuso horário de Fortaleza;
- jornada pública de educação financeira apresentada uma lição por vez, com progresso e navegação guardados na sessão do navegador; inclui conteúdos introdutórios sobre inflação, planejamento de reserva para imprevistos e conceitos de CDB, Tesouro IPCA+, fundos, câmbio e criptoativos, com atividades de reflexão e referências externas;
- testes automatizados para cadastro e perfil, autenticação, isolamento dos dados por conta, cálculo diário, validação e percurso da trilha.

Ainda não fazem parte da versão atual: progresso permanente da trilha associado à conta (o avanço atual é mantido na sessão do navegador), cálculo automático de percentual para a caixinha, edição e exclusão de lançamentos, relatórios por período, cálculo do prazo para acumular o patrimônio simulado ou avaliação das trilhas com participantes. A contribuição à caixinha é informada manualmente; a regra de percentual deve ser definida com os participantes. Lançamentos criados antes da introdução de contas não têm proprietário associado e, por segurança, não aparecem no painel de nenhuma conta. O banco SQLite local é apropriado para desenvolvimento e demonstração; não publicar dados de participantes nem tratar o protótipo como serviço pronto para produção. O diagrama de classes e serviços está em `docs/DIAGRAMA_CLASSES_E_SERVICOS.md`.

## 8. Avaliação e registro de resultados

O relatório propõe três indicadores principais:

- **Adesão:** quantos dos trabalhadores convidados participaram ou testaram a solução, incluindo o painel e as trilhas, registrando sempre o total de convidados, seus perfis relevantes e o período de observação.
- **Percepção de controle financeiro:** mudança relatada pelos participantes, coletada com perguntas simples antes/depois ou ao final da atividade.
- **Usabilidade e satisfação:** facilidade de uso e satisfação com a ferramenta, coletadas por instrumento breve e acessível.

Definir os instrumentos, denominadores e critérios antes da coleta. Relatar números reais, período, quantidade de respostas e limitações; não inventar resultados nem confundir presença, uso do protótipo e impacto financeiro. Sempre que possível, apresentar dados agregados e evitar coletar nomes, saldos, comprovantes ou outros dados financeiros identificáveis sem necessidade e autorização apropriada.

## 9. Cuidados na atividade de campo

- Seguir as orientações da instituição e da tutoria para visitas, autorização e participação voluntária.
- Explicar em linguagem simples a finalidade da atividade, o que será registrado e como as informações serão utilizadas.
- Não inserir dados reais identificáveis da comunidade em telas de demonstração, capturas, repositório ou documentação pública.
- Pedir autorização antes de registrar ou divulgar imagem, áudio, depoimento identificável ou informação pessoal.
- Tratar dificuldades e limites encontrados como parte dos resultados, sem prometer ganhos financeiros ou afirmar impacto que não tenha sido medido.

## 10. Diretriz para o trabalho futuro

As próximas decisões e entregas devem partir deste contexto e priorizar a validação da jornada de trilhas com o público geral, a validação do painel e a evolução da gestão de caixa contextualizada ao perfil escolhido. A jornada já apresenta uma lição por vez e mantém o avanço na sessão do navegador; persistir o progresso entre dispositivos ou sessões é uma evolução futura. Antes de implementar novas funcionalidades, verificar sua relação com o problema, o público, os ODS e o tempo disponível. Atualizar este documento quando houver mudança de tecnologia ou escopo, validação de campo, decisão da tutoria ou resultado mensurado.
