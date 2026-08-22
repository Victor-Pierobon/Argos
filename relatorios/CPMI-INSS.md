# CPMI-INSS

**Resultado: pulado — gap estrutural, confirmado após execução de `main.py` (não houve merge na Definitiva).**

## Motivo

As 9 proposições do tema "CPMI-INSS" na base manual (`Monitoramento_Consolidado.xlsx`, coluna `Tema`)
são 100% do tipo `REQ` (requerimento, Câmara/Senado/Congresso). `main.py` não consulta esse tipo de
proposição — mesmo gap estrutural documentado em HANDOFF §5, já confirmado em "Audiência Pública"
(143/143 REQ/OFC/RQS) e em "CPI" (8/8 SF|REQ, ver `relatorios/CPI.md`).

Diferente de "CPI", aqui o gap só ficou claro depois de rodar o pipeline (as keywords do tema —
`INSS`, `comissão mista`, `CPMI`, `fraude(s)`, `previdência(s)` — são todas termos genéricos e
plausíveis à primeira vista). `main.py "CPMI-INSS" --exigir-aviacao` gerou 545 candidatos. Checagem
por amostragem em múltiplos ângulos (as 4 linhas que bateram a keyword mais específica `cpmi`; as 99
linhas de 2025; as 28 linhas cuja ementa cita literalmente `inss`/`aposentad`/`desconto`/`previdenc`)
não encontrou nenhuma proposição genuinamente sobre a CPMI que investiga fraudes em descontos de
aposentados do INSS (o escândalo de 2025) — todo hit foi colisão incidental dos termos genéricos
(`previdência`, `fraude`, `comissão mista`) em textos integrais de PLs sobre assuntos completamente
não relacionados (ex.: remuneração de servidores, vetos a leis previdenciárias antigas, seguro
privado, CPMIs de outros temas). As 2 únicas proposições da base manual com conteúdo real (`CN|REQ
3158/2026` e `CN|REQ 3147/2026`, pedidos de informação ao Diretor-Presidente da ANAC sobre uso de
aeronave) são justamente do tipo `REQ` que o pipeline não busca.

## Decisão

Seguido HANDOFF §9 (mesmo critério do passo 1, aplicado a posteriori pela evidência do resultado):
tema marcado como pulado, sem curadoria, sem merge na Definitiva. `status` alterado para `concluido`
em `config/keywords.json` para não ser reprocessado pelo loop. O piloto gerado
(`Monitoramento_Piloto_CPMIINSS.xlsx`) não foi versionado (gitignored) e não teve nenhuma linha
aprovada.

## Pendência

Mesma de "CPI": se o pipeline ganhar ingestão de tipos `REQ/RQS/OFC/MPOR/PUB`, este tema deveria ser
reaberto — inclui pelo menos os dois `REQ` sobre a ANAC citados acima.
