# FNAC

## Resumo

- **Candidatos brutos**: 76 (Câmara 47 + Senado/Congresso 29, após `--exigir-aviacao`)
- **Aprovados**: 52 (68%)
- **Reprovados**: 24
- **Filtro usado**: `--exigir-aviacao`
- **Keywords**: já prontas em `config/keywords.json` (`FNAC`, `Fundo Nacional da Aviação Civil`,
  `fundo aeronáutico`, `fundo-aeronáutico`)

## Observações e decisões não óbvias

1. **Colisão de homônimo confirmada para a keyword "fundo aeronáutico" (15 linhas)**: "Fundo
   Aeronáutico" é um fundo distinto, do Comando da Aeronáutica (Decreto-Lei 8.373/1945, receita de
   tarifas de navegação aérea militar/contribuições de trabalhadores), **não** o FNAC — Fundo Nacional
   de Aviação Civil (Lei 12.462/2011, gerido pela SAC/ANAC/Min. Portos e Aeroportos). Confirmado lendo o
   texto integral de cada ocorrência (várias listam os dois fundos lado a lado como itens distintos, ex.
   `PLP 137/2020`: "I – Fundo Nacional de Aviação Civil; ... IV – Fundo Aeronáutico"). Reprovadas todas
   as 15 linhas cuja única keyword batida foi "fundo aeronáutico". Uma 16ª linha (`PL 4719/2023`)
   colidiu com um **terceiro** fundo homônimo — "Fundo Aeronáutico (CT-Aeronáutico)", fundo setorial do
   FNDCT para pesquisa científica, nada a ver com aviação civil.
2. **Créditos orçamentários extraordinários (MPV) que creditam/cancelam a unidade orçamentária do
   FNAC foram aprovados (7)**: conferido o texto integral — cada um lista o FNAC como
   "Órgão/Unidade" específico recebendo ou tendo cancelado um valor determinado (ex. `MPV 1368/2026`:
   R$ 8 bi só para o Min. de Portos e Aeroportos/FNAC). Isso é dispositivo operativo real sobre o objeto
   do tema (o dinheiro do fundo muda por força de lei), mesmo quando a ementa do MPV é genérica
   ("abre crédito extraordinário... para os fins que especifica") e o MPV também credita dezenas de
   outros órgãos. Decisão registrada aqui por não ser óbvia — poderia se argumentar que é "menção
   incidental numa lista genérica", mas a diferença chave é que o FNAC é o sujeito direto de uma ação
   financeira (crédito/cancelamento de valor), não apenas citado en passant.
3. **Vetos presidenciais (`VET`) exigiram checar se o dispositivo *efetivamente vetado* trata do FNAC,
   não só se "FNAC"/"Lei 12.462" aparece em algum lugar do documento**: esses documentos sempre
   incluem o texto integral da lei convertida (autógrafo), então uma busca simples por keyword acerta
   mesmo quando o FNAC só aparece na parte da lei que *não* foi vetada. Abertas as razões de veto uma a
   uma: 3 vetos tratam diretamente de dispositivo do FNAC (aprovados — `VET 30/2016`, `VET 31/2018`,
   `VET 15/2020`, `VET 47/2024`); 6 vetos têm "12.462" só na lista de leis alteradas ou o FNAC só no
   texto não vetado (reprovados — `VET 4/2015`, `VET 37/2020`, `VET 45/2020`, `VET 59/2020`,
   `VET 16/2021`, `VET 29/2024`).
4. **Leis que listam o FNAC nominalmente entre um pequeno número de fundos públicos afetados por uma
   regra comum foram aprovadas (3)**: `PLP 137/2020`, `PLP 167/2020`, `PLP 210/2024` — cada uma libera
   uso de superávit/aplicação de recursos para uma lista curta (8–16) de fundos nomeados, com o FNAC
   como item explícito da lista operativa (não uma citação de contexto).
5. **`MSC 1196/2024`** reprovada como duplicata administrativa — só encaminha ao Congresso o texto da
   `MPV 1260/2024`, já contabilizada separadamente.
6. **`REQ 16/2022`** (audiência pública sobre preço de passagens aéreas) reprovada — FNAC citado de
   passagem na justificativa (histórico legislativo), não é o objeto do requerimento.
   **`REQ 19/2024`** aprovada — é destaque para votação em separado de emenda ao `PL 4388/2023` que é
   inteiramente sobre uso de recursos do FNAC (querosene de aviação na Região Norte).
7. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 76 linhas, bem abaixo do teto de 1000).

## Aprovados (52), agrupados por padrão

**Dispositivo direto de lei/PL sobre aplicação, alocação ou regras do FNAC (23)**: `CD|RIC 77/2015`,
`CD|RIC 1246/2015`, `CD|MPV 714/2016`, `CD|PLV 13/2016`, `CD|PL 7425/2017`, `CD|RIC 3082/2017`,
`CD|PL 3101/2019`, `CD|PL 3767/2019`, `CD|PL 5442/2020`, `CD|PLV 8/2020`, `CD|PLV 23/2020`,
`CD|PLV 30/2020`, `CD|PL 2026/2021`, `CD|PL 4121/2021`, `CD|RIC 860/2021`, `CD|PL 1041/2022`,
`CD|PL 3057/2022`, `CD|PL 3221/2023`, `CD|RIC 2660/2023`, `CD|PL 2868/2025`, `CD|PL 3609/2025`,
`CD|PL 4163/2025`, `CD|RIC 3735/2025`, `CD|MPV 1349/2026`.

**Créditos orçamentários extraordinários que creditam/cancelam a unidade orçamentária FNAC (7)**:
`CD|MPV 667/2015`, `CD|MPV 839/2018`, `CD|MPV 941/2020`, `CD|MPV 1233/2024`, `CD|MPV 1260/2024`,
`CD|MPV 1368/2026`.

**Lei que nomeia o FNAC entre poucos fundos públicos afetados por regra comum (3)**:
`CD|PLP 137/2020`, `CD|PLP 167/2020`, `CD|PLP 210/2024`.

**Vetos presidenciais a dispositivo específico sobre o FNAC (4)**: `CN|VET 30/2016` (uso de recursos
para formação de pilotos/aeroclubes), `CN|VET 31/2018` (alocação para aeroportos amazônicos),
`CN|VET 15/2020` (alocação da TEI ao Fungetur), `CN|VET 47/2024` (financiamento BNDES com recursos do
FNAC).

**Senado — dispositivo direto sobre o FNAC (14)**: `SF|PLS 612/2015`, `SF|PLS 258/2016` (art. 368 do
Código Brasileiro de Aeronáutica, prioridade para aeródromos da Amazônia Legal), `SF|PLS 428/2016`,
`SF|PLS 468/2017`, `SF|PL 2406/2019`, `SF|PL 484/2020`, `SF|PL 3737/2020`, `SF|PLP 272/2020`,
`SF|PL 885/2021`, `SF|PL 3613/2021`, `SF|PL 4388/2023`, `SF|REQ 19/2024` (destaque de votação de
emenda ao PL 4388/2023), `SF|PL 1600/2025`, `SF|PL 1612/2026`.

## Reprovados (24), agrupados por padrão

**Homônimo "Fundo Aeronáutico" (Comando da Aeronáutica, Decreto-Lei 8.373/1945) — não é o FNAC (15)**:
`CD|MPV 866/2018`, `CD|PLV 4/2019`, `CD|MSC 201/2019`, `CD|MSC 433/2019`, `CD|MSC 691/2020`,
`CD|MSC 84/2021`, `CD|MSC 109/2022`, `CD|PL 3819/2024`, `CD|RIC 1772/2026`, `CD|RIC 1815/2026`,
`CD|RIC 1816/2026`, `SF|PL 79/2020`, `SF|PLP 204/2025`, `CN|VET 19/2024`, `CN|VET 48/2024`.

**Homônimo "Fundo Aeronáutico (CT-Aeronáutico)" do FNDCT — terceiro fundo, pesquisa científica (1)**:
`CD|PL 4719/2023`.

**Veto presidencial: FNAC só no texto da lei convertida, dispositivo efetivamente vetado é outro (6)**:
`CN|VET 4/2015` (crédito de IPI/reorganização societária), `CN|VET 37/2020` (saque de FGTS por
aeronautas), `CN|VET 45/2020` (contribuição de operadores portuários), `CN|VET 59/2020` (marcadores
RP8/RP9 de emendas), `CN|VET 16/2021` (cargos do Corpo de Bombeiros/PM do DF), `CN|VET 29/2024`
(hospedagem/condomínio hoteleiro).

**Duplicata administrativa (1)**: `CD|MSC 1196/2024` (só encaminha ao Congresso o texto da já
computada `MPV 1260/2024`).

**Menção incidental em justificativa, objeto real é outro (1)**: `SF|REQ 16/2022` (audiência pública
sobre preço de passagens aéreas; FNAC citado só como histórico).
