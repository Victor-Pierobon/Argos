# Criação de subcomissão

- **Flag**: `--exigir-aviacao` (keywords.json)
- **Keywords**: subcomissão, subcomissões, comissão especial, comissões especiais, comissão-especial
- **Candidatos brutos**: Câmara 614 → 45 pós-filtro; Senado+Congresso 346 → 55 pós-filtro
- **Piloto gerado**: 100 linhas
- **Aprovados**: **1/100**

## Decisão prévia (passo 1)

A base manual (`Monitoramento_Consolidado.xlsx`) tem só 1 proposição prévia para este tema
(`CD|REQ`, fora do escopo de tipo que `main.py` consulta). Com n=1 não há evidência estatística
comparável aos casos de gap estrutural confirmado (CPI: 8/8 REQ; CPMI-INSS: 9/9 REQ) — decidi **não
pular** e rodar o pipeline normalmente, priorizando recall (HANDOFF §7).

## Aprovado

- **SF|REQ 47/2019** — Requerimento de criação de Subcomissão Temporária do Senado para acompanhar
  as investigações sobre a prisão, em Sevilha (Espanha), de militar da comitiva presidencial com 39kg
  de cocaína na bagagem transportada pela Força Aérea Brasileira, ocorrida no aeroporto de Sevilha.
  Dispositivo operativo real de criação de subcomissão, com objeto genuinamente ligado a aeroporto/
  aeronave militar (não incidental).

## Falso-positivos (99), por padrão

O resultado bruto é dominado por dois padrões estruturais de ruído, ambos confirmados por checagem
do texto integral em cache (não só pela ementa):

**Padrão 1 — "comissão especial" / "comissões especiais" (63 proposições).** A expressão aparece ou
(a) na biografia do homenageado, dentro da justificativa de PLs de denominação/homenagem, listando as
comissões especiais que ele integrou ao longo da carreira parlamentar (confirmado em `CD|PL 3655/2015`
— "Ferrovia Senador João Ribeiro" — cujo texto menciona "Comissões Especiais: de Concessão e
Distribuição do Gás Canalizado..." só na biografia); ou (b) como nota de trâmite regimental, já que
todo PL/PEC/MPV que altera Código, cria/extingue Ministério, ou tem matéria complexa é automaticamente
distribuído a uma comissão especial ad hoc pela Mesa, independente do assunto. Nenhuma relação com o
objeto do tema.

Chaves: CD|PL 11/2015, CD|PL 733/2015, CD|PL 3655/2015, CD|RIC 1364/2015, CD|PL 5198/2016,
CD|MPV 726/2016, CD|PDC 576/2016, CD|PLV 20/2016, CD|RIC 1565/2016, CD|MPV 782/2017, CD|PLV 9/2017,
CD|PLV 30/2017, CD|PL 5693/2019, CD|PL 5893/2019, CD|PL 6093/2019, CD|MPV 870/2019, CD|PLV 10/2019,
CD|PL 2057/2021, CD|PLP 111/2021, CD|PLP 112/2021, CD|PDL 821/2021, CD|RIC 1044/2021, CD|RIC 1053/2021,
CD|PL 272/2022, CD|PL 1006/2022, CD|MPV 1237/2024, CD|RIC 1343/2024, CD|MSC 486/2024, CD|PL 6170/2025,
CD|PEC 2/2025, CD|PL 3692/2026, SF|PEC 32/2015, SF|PLS 44/2015, SF|PLS 104/2015, SF|PLS 495/2015,
SF|PLS 210/2016, SF|PLS 251/2016, SF|PLS 366/2016, SF|PEC 9/2017, SF|PLS 2/2017, SF|PLS 68/2017,
SF|PLS 249/2017, SF|PL 1542/2019, SF|PL 3693/2019, SF|PL 5462/2019, SF|PEC 110/2019, SF|PL 2760/2020,
SF|PL 4495/2020, SF|PDL 1118/2021, SF|PDL 1120/2021, SF|PDL 1119/2021, SF|PL 2326/2022, SF|PL 2327/2022,
SF|PL 2991/2022, SF|PL 363/2023, SF|PL 1388/2023, SF|REQ 324/2023, SF|REQ 330/2023, SF|REQ 57/2024,
CN|VET 39/2016, CN|VET 39/2017, CN|VET 31/2018, CN|VET 21/2019

(nota: `SF|PL 3693/2019`, que altera o Código Brasileiro de Aeronáutica, foi reprovado *para este tema*
porque a keyword batida foi só "comissão especial"/trâmite — o conteúdo é sobre responsabilidade de
transportador aéreo, não sobre criação de comissão/subcomissão; pode ser relevante a outro tema já
processado, ex. Direitos do Passageiro.)

**Padrão 2 — "subcomissão" / "subcomissões" (35 proposições).** A expressão aparece na assinatura ou
justificativa como filiação/cargo do autor em uma subcomissão temática não relacionada ao tema
(confirmado em `SF_8701550.txt`/REQ de licença para missão oficial: "presidente da Subcomissão de
Defesa Cibernética"), ou como nota de trâmite regimental — nunca como proposta de criação de
subcomissão de aviação.

Chaves: CD|PL 7410/2017, CD|PL 9436/2017, CD|PL 9831/2018, CD|PL 1269/2019, CD|RIC 683/2019,
CD|RIC 1215/2021, CD|PL 2478/2022, CD|RIC 1959/2023, CD|RIC 4041/2024, CD|PL 733/2025,
CD|PLP 221/2025, CD|MSC 1017/2025, CD|PL 3021/2026, CD|PL 3082/2026, SF|PEC 67/2015, SF|PLS 257/2018,
SF|PLS 261/2018, SF|REQ 99/2019, SF|PDL 1127/2021, SF|REQ 25/2022, SF|REQ 592/2022, SF|REQ 456/2024,
SF|REQ 502/2024, SF|REQ 506/2024, SF|REQ 508/2024, SF|REQ 509/2024, SF|REQ 511/2024, SF|PL 4/2025,
SF|REQ 31/2025, SF|REQ 57/2025, SF|REQ 72/2025, SF|REQ 105/2025, SF|REQ 541/2025, SF|REQ 556/2025,
SF|REQ 673/2025

**Caso individual — SF|REQ 22/2021.** Requerimento genuíno de criação de Subcomissão Temporária, mas
com objeto de crise migratória do Afeganistão (acolhimento humanitário). O único vínculo com aviação é
a expressão genérica "fronteiras terrestres e aéreas" no texto (confirmado em `SF_8157356.txt`) — sem
relação real com o setor regulado pela ANAC. Reprovado.

## Merge

1 linha aprovada mesclada em `Monitoramento_ANAC_Definitivo.xlsx` (campo a campo por nome de coluna,
dedup por `(Chave Proposição, Tema)` — não havia duplicata).
