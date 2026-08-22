# CPI

**Resultado: pulado — gap estrutural, sem execução de `main.py`.**

## Motivo

As 8 proposições do tema "CPI" na base manual (`Monitoramento_Consolidado.xlsx`, coluna `Tema`) são
100% do tipo `SF|REQ` (requerimento no Senado). `main.py` não consulta esse tipo de proposição —
gap estrutural documentado em HANDOFF §5, mesmo caso já confirmado em "Audiência Pública" (143/143
REQ/OFC/RQS). Rodar o pipeline geraria zero candidatos reais e não teria como recuperar as 8
proposições da base.

## Decisão

Seguido HANDOFF §9 passo 1: tema marcado como pulado, sem rodar `main.py`, sem curadoria. Keywords e
flag já preparadas em `config/keywords.json` ficam registradas mas não foram usadas — `status`
alterado para `concluido` para não ser reprocessado pelo loop.

## Pendência

Se algum dia o pipeline ganhar ingestão de tipos `REQ/RQS/OFC/MPOR/PUB`, este tema (e "Audiência
Pública") deveria ser reaberto.
