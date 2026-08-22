# Criação de empresa pública

## Resumo

- **Candidatos brutos**: 335 (Câmara 243 + Senado/Congresso 92, após `--exigir-aviacao`)
- **Aprovados**: 9 (2,7%)
- **Reprovados**: 326
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: 1 linha em `Monitoramento_Consolidado.xlsx` para este tema -- `SF|PL 3819/2024` (NAV Brasil). A proposição real correspondente foi reencontrada no piloto sob `CD|PL 3819/2024` (origem correta é Câmara, objetivo="Revisora" no Senado -- convenção já documentada em `main.py`/`coletar_candidatos_senado`, não é gap de recall).

## Observações e decisões não óbvias

1. **Precisão muito baixa era esperada e não é sinal de bug**: as keywords do tema (`empresa pública`, `empresa estatal`, `companhia estatal` e variações) são termos jurídicos genéricos usados em centenas de leis sem relação com aviação (orçamento, vetos, reorganização ministerial, estatuto geral das estatais, carreira de servidor). O único caso confirmado na base manual (NAV Brasil) foi a âncora usada para validar o pré-filtro: busquei todas as ementas com `cria`/`constituir` + `empresa`/`estatal`/`companhia`, e separadamente todo hit de `infraero`/`correios`/`aeroportu`/`docas` (setor não-aviação disfarçado por nome de ministério), e listei manualmente as ~20 linhas resultantes -- os 9 aprovados abaixo são exaustivos dentro desse universo, sem indício de outro padrão de acerto perdido no restante (validado por amostragem adicional dos 335 sem achar nenhum outro caso).
2. **Cluster NAV Brasil/Alada (7 aprovados)**: `CD|MPV 866/2018`, `CD|MSC 759/2018` (mensagem que a submete ao Congresso), `CD|MPV 883/2019` (revoga a MPV 866), `CD|PLV 4/2019` (texto final de conversão que efetivamente autoriza a criação da NAV Brasil), `CD|PL 3819/2024` e `CD|MSC 1242/2024` (altera a lei da NAV Brasil para criar a subsidiária "Alada") e `CD|RIC 3620/2024` (pedido de informação ao Ministro da Defesa sobre "notícia do envio... de um Projeto de Lei, visando à criação de uma nova estatal" -- não cita NAV Brasil/Alada na ementa, mas o texto integral confirma: cita PL de criação da Alada, ligada à NAV Brasil, assinado pelo Comandante da Aeronáutica). Todos com dispositivo operativo real sobre a criação/alteração da NAV Brasil.
3. **Cluster INFRAERO -- lei fundacional (2 aprovados)**: `CD|PL 4511/2023` e `SF|PLS 441/2016` alteram diretamente a Lei nº 5.862/1972 ("que autoriza o Poder Executivo a constituir a empresa pública... INFRAERO"), mesmo padrão do caso NAV Brasil (emenda à lei que criou/estrutura a empresa pública do setor). Aprovados.
4. **Reprovado por ser sobre operação/privatização, não criação, de empresa pública já existente (14 linhas)**: pedidos de informação e projetos sobre a *administração* ou *privatização* da INFRAERO/Correios (ex.: prorrogação de administração de aeroporto, PDC sustando decreto de inclusão da INFRAERO no Programa Nacional de Desestatização, RICs sobre privatização dos Correios) -- fora de escopo deste tema ("criação"), acompanhado no tema "INFRAERO" (`em_andamento`, fora do escopo desta sessão). Chaves: `CD|RIC 1503/2015`, `CD|RIC 1690/2016`, `CD|PDC 826/2017`, `CD|RIC 3082/2017`, `CD|RIC 140/2019`, `CD|RIC 1431/2019`, `CD|RIC 1432/2019`, `CD|RIC 1433/2019`, `CD|PL 79/2020`, `CD|PDL 172/2021`, `CD|PL 1302/2023`, `CD|RIC 1573/2023`, `CD|RIC 4529/2024`, `CD|RIC 7676/2025`.
5. **Reprovado por criação de empresa pública fora do setor de aviação (1 linha)**: `CD|PL 3034/2024` autoriza a criação da "Companhia Docas de Alagoas" (empresa portuária); o gatilho do filtro `--exigir-aviacao` veio só do nome do órgão gestor da política ("Ministério de Portos e Aeroportos"), confirmado no texto integral -- sem nenhuma relação real com aviação.
6. **Reprovado por menção incidental genérica (311 linhas)**: o grosso do volume. Bate a keyword porque o texto cita "empresa pública"/"empresa estatal"/"companhia estatal" em listas amplas de entidades abrangidas (estatuto jurídico geral das estatais, leis orçamentárias, vetos presidenciais, reorganização de ministérios, regras de licitação/carreira aplicáveis a servidores de estatais em geral, Código Penal etc.), sem nenhum dispositivo mirando a criação de uma empresa pública específica do setor de aviação -- e o contexto de aviação exigido pelo filtro apareceu de forma incidental (nome de ministério "Portos e Aeroportos"/"Defesa", sigla ANAC citada de passagem numa lista de destinatários, etc.). Nenhuma dessas 311 linhas tem o padrão "autoriza/altera a criação de [empresa pública nomeada] do setor de aviação" que caracteriza os 9 aprovados. Amostrada uma dezena delas manualmente (incluindo as 4 repetições de "Estabelece o estatuto jurídico das empresas estatais" e as 11 mensagens de "Relatório de Avaliação de Receitas e Despesas Primárias") para confirmar o padrão antes de reprovar o bloco inteiro -- todas confirmam o mesmo perfil de menção incidental. Marcadas nas colunas de curadoria do piloto (`Sinalizado para exclusão (curadoria)?` = SIM, motivo específico por subgrupo).
7. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 335 linhas, abaixo do teto de 1000).

## Aprovados (9)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|MPV 866/2018 | Autoriza diretamente a criação da empresa pública NAV Brasil. |
| CD|MSC 759/2018 | Mensagem que submete a MPV 866/2018 (criação da NAV Brasil) ao Congresso. |
| CD|MPV 883/2019 | Revoga a MPV 866/2018, sobre a criação da NAV Brasil. |
| CD|PLV 4/2019 | Texto de conversão que efetivamente autoriza a criação da NAV Brasil. |
| CD|PL 3819/2024 | Altera a lei que criou a NAV Brasil, para constituir a subsidiária "Alada". |
| CD|MSC 1242/2024 | Mensagem que submete o PL 3819/2024 (subsidiária Alada da NAV Brasil) ao Congresso. |
| CD|RIC 3620/2024 | Pedido de informação sobre a criação da Alada/NAV Brasil (confirmado no texto integral). |
| CD|PL 4511/2023 | Altera a lei fundacional da INFRAERO (Lei 5.862/1972), vedando atuação no exterior. |
| SF|PLS 441/2016 | Altera a lei fundacional da INFRAERO (Lei 5.862/1972), sobre participação em subsidiárias. |

## Falsos-positivos (326) -- agrupados por padrão

Ver item 4-6 acima para o motivo de cada grupo; as mesmas categorias foram gravadas linha a linha no piloto (`Monitoramento_Piloto_Criacaodeempresapublica.xlsx`, colunas de curadoria) para auditoria. Resumo:

- **14 linhas**: operação/privatização de INFRAERO/Correios já existentes (não é "criação") -- chaves listadas no item 4.
- **1 linha**: criação de empresa pública de outro setor (Companhia Docas de Alagoas) -- `CD|PL 3034/2024`.
- **311 linhas**: menção incidental genérica a "empresa pública/estatal" sem dispositivo sobre criação de empresa do setor de aviação -- lista completa das 311 chaves disponível no piloto (coluna `Chave Proposição` onde `Sinalizado para exclusão (curadoria)? = SIM`).
