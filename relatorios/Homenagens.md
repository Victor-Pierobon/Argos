# Homenagens

**Resultado: pulado — gap estrutural, sem execução de `main.py`.**

## Motivo

As 12 proposições do tema "Homenagens" na base manual (`Monitoramento_Consolidado.xlsx`, coluna
`Tema`) são 100% dos tipos `REQ` (6), `OFC` (5) e `RQS` (1). `main.py` não consulta esses tipos de
proposição — gap estrutural documentado em HANDOFF §5, mesmo caso já confirmado em "Audiência
Pública" (143/143 REQ/OFC/RQS) e em temas correlatos já pulados ("Moçao de Aplausos/Louvor",
"Moçao de Repúdio", "Moção de Apelo"). Rodar o pipeline geraria zero candidatos reais e não teria
como recuperar as 12 proposições da base.

## Decisão

Seguido HANDOFF §9 passo 1: tema marcado como pulado, sem rodar `main.py`, sem curadoria. Keywords e
flag já preparadas em `config/keywords.json` ficam registradas mas não foram usadas — `status`
alterado para `concluido` para não ser reprocessado pelo loop.

## Pendência

Se algum dia o pipeline ganhar ingestão de tipos `REQ/RQS/OFC/MPOR/PUB`, este tema (e os demais
listados acima) deveria ser reaberto.
