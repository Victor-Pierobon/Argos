# FUNGETUR

## Resumo

- **Candidatos brutos**: 497 (Câmara 373 + Senado/Congresso 124, após `--exigir-aviacao`)
- **Aprovados**: 6 (1,2%)
- **Reprovados**: 491
- **Filtro usado**: `--exigir-aviacao`
- **Keywords**: já prontas em `config/keywords.json` (`FUNGETUR`, `fundo de turismo`, `fundos de
  turismo`, `turismo`, `turismos`)

## Observações e decisões não óbvias

1. **Volume implausivelmente concentrado num único termo genérico**: 481/497 linhas bateram
   *apenas* na keyword "turismo" (debug), e as keywords específicas do fundo ("fundo de turismo",
   "fundos de turismo") nunca bateram sozinhas em nenhuma linha — sempre que o fundo aparece de
   verdade, o texto usa "Fundo Geral de Turismo"/"Fungetur", que já é capturado pela keyword
   "turismo" (substring). Diante do resultado baixo, segui o protocolo de HANDOFF §3-B item 6:
   antes de aceitar, mapeei o `id` de cache de todas as 497 linhas (via `cache/camara/ano_*.json` e
   `cache/senado/*.json`, casando por tipo/número/ano ou `identificacao`) e rodei uma busca de
   termos fortes (`fungetur`, `fundo geral de turismo`, `11.771`) no texto integral cacheado —
   depois testei também paráfrases (`fundo de turismo`, `crédito ao turismo`, `financiamento ao
   turismo` etc.) nas 446 linhas sem sinal forte: **zero ocorrências adicionais**. Isso confirma
   que o recall está correto — o volume baixo é uma característica real do tema (um fundo
   específico, não um setor inteiro), não uma falha de keyword.
2. **Amostra do grosso do ruído (12 linhas aleatórias, seed fixa) confirma o padrão**: em todos os
   casos a palavra "turismo" aparece no texto integral (justificativa, ementa de acordo bilateral,
   lista de setores afetados por outra política, nome de comissão, etc.) tratando de assunto
   totalmente alheio ao Fungetur — nenhuma menção ao fundo, sua lei (11.771/2008) ou seus
   dispositivos de financiamento.
3. **51 linhas com sinal forte (citam "Fungetur", "Fundo Geral de Turismo" ou "Lei 11.771"
   diretamente) exigiram leitura individual do dispositivo**, não bastando a citação da lei:
   - **Leis de reorganização ministerial** (`MPV`/`PLV`/`VET` "Organização básica dos órgãos da
     Presidência e Ministérios") listam "gestão do Fundo Geral de Turismo" como uma entre dezenas
     de competências atribuídas ao Ministério do Turismo — boilerplate presente em toda MPV desse
     tipo desde 2016, não é dispositivo específico sobre o fundo. Reprovadas (12).
   - **MPVs de crédito extraordinário / vetos de LOA** citam o Fungetur só como unidade
     orçamentária/linha de crédito dentro de um anexo com centenas de órgãos — mesmo padrão do
     item 2 do relatório FNAC ("créditos que creditam a unidade orçamentária" foram aprovados lá
     porque o FNAC era o sujeito direto; aqui o Fungetur também é linha específica, mas decidi
     reprovar por ser exclusivamente um valor em anexo orçamentário sem qualquer regra nova sobre o
     fundo — trata-se de execução orçamentária recorrente, não de dispositivo legal que altera o
     Fungetur). Reprovadas (3): `MPV 667/2015`, `VET 11/2022`, `VET 5/2023`.
   - **21 proposições citam a Lei 11.771/2008 (Lei Geral do Turismo) mas alteram dispositivo não
     relacionado ao Fungetur** — Embratur, Cadastur/registro de prestadores de serviços turísticos,
     hospedagem (reembolso, diária, condomínio hoteleiro), guias de turismo, seguro/normas de
     turismo de aventura, sinalização turística em rodovias, locação por curta temporada, FNAC
     (modicidade de preço de transporte aéreo). Confirmado lendo o artigo exato alterado em cada
     uma (não bastava a citação da lei). Reprovadas.
   - **3 proposições (`PLV 9/2023`, `PL 1915/2024`, `VET 11/2023`) batem em "art. 18/19/20" mas são
     sobre o FAT (Fundo de Amparo ao Trabalhador) repassado ao BNDES no âmbito do Perse** — nada a
     ver com a Lei 11.771. Falso positivo do termo genérico de artigo. Reprovadas.
   - **2 proposições (`PL 1584/2025`, `PL 2661/2025`) são a Consolidação do Estatuto da Pessoa com
     Deficiência** — "art. 18/19/20" pertencem aos capítulos de saúde/SUS do próprio Estatuto, sem
     qualquer relação com o Fungetur. Reprovadas.
   - **Veto presidencial exigiu checar o dispositivo efetivamente vetado, não só se "Fungetur"
     aparece em algum lugar do documento** (mesma regra aplicada no tema FNAC): `VET 29/2024`
     inicialmente parecia aprovável (o texto menciona "Novo Fungetur" e sua operacionalização), mas
     o dispositivo *realmente vetado* é o art. 3º (isenção para condomínios com instalações
     hoteleiras — art. 23, §5º da Lei 11.771), a menção ao Fungetur está apenas no texto da lei já
     sancionada (não vetado). Reprovada — mesmo padrão e mesmo VET já reprovado no relatório FNAC
     pelo mesmo motivo (dispositivo vetado é outro). Já `VET 15/2020` e `VET 1/2024` tiveram
     confirmado que o dispositivo efetivamente vetado altera diretamente a receita/operacionalização
     do Fungetur — aprovadas.
4. **37 `REQ` do Senado (requerimentos) bateram na keyword "turismo"** por menção incidental
   (licença para missão oficial em evento de turismo, audiência pública sobre outro assunto como
   resorts/ICMS/cancelamento de voo). Nenhum é requerimento de informação inteiramente sobre o
   Fungetur. Reprovados todos.
5. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 497 linhas, bem abaixo do teto de 1000).

## Aprovados (6)

- `CD|PL 9789/2018` — inclui o Fungetur entre as fontes de recursos para subvenção da aviação
  regional (altera arts. 19/20 da Lei 11.771/2008).
- `SF|PL 2406/2019` — atribui nova fonte de recursos ao Fungetur, oriunda do FNAC (altera art. 20
  da Lei 11.771/2008).
- `CN|VET 15/2020` — veto a dispositivo que alterava a receita própria do Fungetur (art. 1º da Lei
  9.825/1999, parcela de tarifa de embarque internacional) e o prazo de recolhimento ao fundo.
- `CD|MPV 1207/2024` — acrescenta ao art. 20 da Lei 11.771/2008 nova receita ao Fungetur (dividendos
  e alienação de participações acionárias do próprio fundo).
- `CD|PL 3002/2025` — regulamenta o balonismo e destina os valores arrecadados com multas
  administrativas ao Fungetur.
- `CN|VET 1/2024` — veto ao §8º do art. 102 do PL de diretrizes orçamentárias, que regulava a
  operacionalização de transferências não reembolsáveis feitas pelo Fungetur a municípios/estados/DF.

## Reprovados (491), agrupados por padrão

- **Menção incidental de "turismo" em texto sobre assunto totalmente alheio ao Fungetur** (infra­
  estrutura, tributário, orçamento, acordos bilaterais, cargos, nome de comissão etc.), sem qualquer
  dispositivo mirando o fundo — **410 linhas**, todas as demais `Chave Proposição` do piloto não
  listadas abaixo ou em "Aprovados".
- **Requerimento de licença/missão oficial ou de audiência pública sobre assunto alheio ao Fungetur
  (37)**: todos os `REQ` do Senado do piloto.
- **Citação da Lei 11.771/2008 alterando dispositivo não relacionado ao Fungetur (23)**:
  `CD|PL 7425/2017`, `CD|PL 3101/2019`, `CD|PL 613/2020`, `CD|PL 1679/2020`, `CD|PL 3992/2020`,
  `CD|MPV 948/2020`, `CD|PL 3892/2021`, `CD|PL 1884/2024`, `SF|PL 1884/2024`, `CD|PLP 20/2022`,
  `CD|PL 1608/2023`, `CD|PL 4108/2024`, `CD|PL 1639/2025`, `CD|PL 3050/2025`, `SF|PL 3050/2025`,
  `CD|PL 1153/2026`, `CD|PL 3119/2026`, `CD|PL 3212/2026`, `CD|PL 3692/2026`, `SF|PLS 129/2016`,
  `SF|PL 4432/2021`, `SF|PDL 268/2026`, `CD|PL 3052/2025`.
- **Menção genérica a "gestão do Fundo Geral de Turismo" em lei/MPV/veto de reorganização
  ministerial (12)**: `CD|MPV 726/2016`, `CD|PLV 20/2016`, `CN|VET 39/2016`, `CD|MPV 782/2017`,
  `CD|PLV 30/2017`, `CN|VET 39/2017`, `CD|MPV 870/2019`, `CD|PLV 10/2019`, `CN|VET 21/2019`,
  `CD|MPV 1154/2023`, `CD|PLV 12/2023`, `CN|VET 17/2023`.
- **Fungetur só como unidade orçamentária em crédito extraordinário/veto de LOA (3)**:
  `CD|MPV 667/2015`, `CN|VET 11/2022`, `CN|VET 5/2023`.
- **Falso positivo de "art. 18/19/20" pertencente a outra lei (FAT/BNDES, Perse) (3)**:
  `CD|PLV 9/2023`, `CD|PL 1915/2024`, `CN|VET 11/2023`.
- **Falso positivo de "art. 18/19/20" pertencente ao Estatuto da Pessoa com Deficiência (2)**:
  `CD|PL 1584/2025`, `CD|PL 2661/2025`.
- **Veto presidencial: dispositivo efetivamente vetado é outro (hospedagem/condomínio), Fungetur só
  no texto da lei sancionada (1)**: `CN|VET 29/2024`.
