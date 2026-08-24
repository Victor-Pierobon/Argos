# Relatório de curadoria — Tema INFRAERO

- **Piloto gerado**: 123 linhas (Câmara: 107 candidatos, Senado+Congresso: 16 candidatos).
- **Aprovados e mesclados na Definitiva**: 81.
- **Reprovados**: 42.
- **Flag usada no `main.py`**: nenhuma (não havia `flag` definida em `config/keywords.json["INFRAERO"]`).
- **Keywords usadas**: `INFRAERO`, `Empresa Brasileira de Infraestrutura Aeroportuária` (já prontas, herdadas do SIGALEI).

## Metodologia

INFRAERO é um nome de entidade específico (não uma keyword genérica), então a maioria dos
resultados batidos são relevantes por natureza — mas ~1/3 do volume bruto batia a keyword apenas
por menção incidental (citação de fonte de dados, item de tabela genérica, comparação em
justificativa de outro tema). Cada uma das 123 linhas foi conferida no texto integral cacheado
(`cache/textos/`), não apenas na ementa, usando ~200 caracteres de contexto ao redor da primeira
ocorrência da keyword — critério do HANDOFF §3-B item 2/6 para volume pequeno/médio.

## Padrões de reprovação (motivo compartilhado, uma vez por grupo)

**Relatório de Avaliação de Receitas e Despesas Primárias (bimestral)** — mensagem padrão do
Executivo ao Congresso que traz uma tabela-resultado financeiro de ~15 estatais federais (Correios,
CODEBA, EMGEA, SERPRO, TELEBRAS, NAV Brasil etc.); a INFRAERO aparece só como uma linha nessa
tabela, sem qualquer disposição específica sobre ela.
`MSC 91/2019, MSC 201/2019, MSC 433/2019, MSC 604/2019, MSC 691/2020, MSC 84/2021, MSC 218/2021, MSC 109/2022, MSC 232/2023, MSC 488/2023, MSC 605/2023, MSC 596/2025, MSC 1350/2025, MSC 210/2026, MSC 433/2026`

**Denominação/homenagem de aeroporto** — PL/PLS que só batiza ou renomeia um terminal/aeroporto;
a INFRAERO é citada apenas como contexto histórico de quem administrou o local, sem dispositivo
operativo sobre a empresa.
`PL 2727/2015, PL 9702/2018, PL 2343/2021, PLS 109/2017`

**Exemplo comparativo em justificativa de outro tema** — proposição sobre Caixa Econômica, BNDES,
BR do Mar (cabotagem) ou evento de acessibilidade, que cita a INFRAERO apenas como precedente/
comparação análoga na justificativa, sem tocar na empresa no dispositivo.
`MPV 995/2020, MSC 439/2020, PL 4199/2020, PL 5719/2023, PL 6095/2025`

**"Estatais" em geral, sem pasta específica** — RIC/REQ sobre situação financeira ou contas de
empresas estatais federais em geral (não vinculadas a uma pasta setorial de aviação/portos); a
INFRAERO é só um nome entre dezenas listadas ou citada como exemplo ao lado dos Correios.
`RIC 1579/2023, RIC 1693/2023, RIC 3962/2024, RIC 1332/2025, REQ 166/2024`

**Citação incidental do texto de uma lei-base** — PL que altera a Lei nº 14.182/2021 num dispositivo
totalmente distinto (ENBPar/ex-empregados Petrobrás); a menção à cisão da Infraero aparece só
porque o texto reproduz o artigo 3º da lei-base na íntegra, não é o objeto do PL.
`PL 1189/2023, PL 4494/2024`

**Anexo de tratado internacional** — acordo comercial (Peru/ACE-35) cujo anexo de "Outras
Entidades" lista a INFRAERO ao lado de dezenas de órgãos de todos os setores do governo, sem
disposição específica sobre ela.
`MSC 713/2016, MSC 369/2019`

**RIC-template sobre variante de Covid-19** — dirigido a Saúde/Relações Exteriores, cita "Infraero,
ANAC" apenas numa lista de "outros órgãos de governo" consultados; sem relação com o objeto do
requerimento (medidas sanitárias).
`RIC 563/2021, RIC 566/2021, RIC 171/2022`

**Casos individuais** (motivo próprio, não se encaixam em padrão comum):
- `RIC 1115/2021` — sobre obras paralisadas financiadas pela União; INFRAERO é um item de uma
  tabela de órgãos levantados em auditoria do TCU, sem menção substantiva.
- `RIC 2981/2017` — sobre incidente pontual com uma jornalista a bordo de um voo; ANAC/Infraero
  são citadas apenas como órgãos "consultados", não é o objeto do requerimento.
- `RIC 1819/2023` — sobre déficit/investimentos no Aeroporto de Ilhéus, cuja administração foi
  delegada ao governo estadual desde 2017; menção à Infraero é só histórica (pré-2017).
- `PL 9875/2018` e `PL 2057/2021` — usam dados da INFRAERO só como fonte estatística na
  justificativa de proposições sobre formulário aduaneiro e propaganda eleitoral em voos,
  respectivamente; tema de fundo não é a INFRAERO.
- `RIC 1889/2026` — sobre registros/dados de aeronaves, dirigido à Defesa/FAB/DECEA; INFRAERO é
  citada apenas como um entre vários possíveis detentores de informação.

## Casos de ambiguidade real, decididos a favor do recall (aprovados)

- `RIC 1266/2025` — pede investimentos/participações de "empresas estatais vinculadas à pasta"
  Ministério de Portos e Aeroportos. Diferente do padrão "estatais em geral": essa pasta cobre um
  conjunto pequeno e majoritariamente aviação/portos (INFRAERO, companhias docas), então aprovado.
- `REQ 5/2020` (Senado, CDR) — audiência pública que nomeia explicitamente a INFRAERO como um dos
  temas a debater (plano de expansão da aviação civil regional). Aprovado.
- `REQ 72/2026` (Senado, CI) — inclusão de convidados numa audiência pública sobre transporte aéreo
  doméstico; INFRAERO é um dos ~10 convidados nomeados, todos do setor de aviação. Aprovado por
  coerência temática da lista (diferente das listas genéricas cross-governo reprovadas acima).
- `PEC 443/2018` — PEC que retira imunidade tributária de empresas públicas/sociedades de economia
  mista; a justificativa cita o próprio precedente judicial da INFRAERO (ARE 638.315) como o caso
  que a PEC busca reverter legislativamente. Aprovado — dispositivo mira diretamente o status
  jurídico que a INFRAERO detém hoje.
- Créditos orçamentários extraordinários com linha dedicada e exclusiva à INFRAERO
  (`MPV 667/2015`, `MPV 709/2015`, `VET 14/2016`) e diretriz orçamentária (LDO/LOA) com programa
  específico de "aeroportos administrados pela INFRAERO" (`VET 1/2024`, `VET 45/2017` — este
  último batido apenas no texto integral, não na ementa) — tratados como financiamento direto
  (critério de aprovação item 4), não como menção incidental em lista.

## Gaps observados (não bloqueantes)

Nenhum achado fora do tema digno de registro em §5 do HANDOFF nesta rodada.
