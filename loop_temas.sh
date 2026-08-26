#!/usr/bin/env bash
# Driver do processamento automático de temas do pipeline ANAC.
# Uma sessão `claude -p` headless por tema (abre/roda/fecha), decidida sempre pelo
# próximo `[ ]` em CHECKLIST_TEMAS.md -- ver HANDOFF.md §9 para a metodologia completa.
#
# Resumível por construção: Ctrl+C ou queda de energia não perde progresso, o estado
# é o que já foi commitado (CHECKLIST_TEMAS.md / config/keywords.json). Rodar de novo
# continua do próximo tema pendente.
set -uo pipefail
cd "$(dirname "$0")"

LOG_DIR="logs_loop"
PROMPT_TEMPLATE="prompts/processar_tema.md"
mkdir -p "$LOG_DIR"

slug() {
  # nome de arquivo seguro a partir do nome do tema
  echo "$1" | tr -c 'A-Za-zÀ-ÿ0-9' '_' | sed 's/_\{2,\}/_/g; s/^_//; s/_$//'
}

echo "$(date -Iseconds) [loop_temas] iniciando"

PREV_TEMA=""

while true; do
  TEMA=$(python3 scripts/proximo_tema.py)

  if [ -z "$TEMA" ]; then
    echo "$(date -Iseconds) [loop_temas] nenhum tema pendente em CHECKLIST_TEMAS.md -- loop concluído."
    break
  fi

  if [ "$TEMA" == "$PREV_TEMA" ]; then
    echo "$(date -Iseconds) [loop_temas] '$TEMA' foi escolhido de novo sem o checklist ter avançado -- a sessão anterior não completou (sem LOOP_STOP, sem erro, mas também sem commit). Parando para investigação humana, em vez de tentar de novo indefinidamente."
    break
  fi
  PREV_TEMA="$TEMA"

  SLUG=$(slug "$TEMA")
  LOGFILE="$LOG_DIR/${SLUG}.log"

  echo "$(date -Iseconds) [loop_temas] processando: $TEMA (log: $LOGFILE)"

  # substituição via bash (não sed): nomes de tema podem conter "/" (ex. "PPA 2024/2027",
  # "Tarifas/Taxas"), o que quebra "s/{{TEMA}}/$TEMA/g" por colidir com o delimitador do sed.
  PROMPT_RAW=$(<"$PROMPT_TEMPLATE")
  PROMPT="${PROMPT_RAW//\{\{TEMA\}\}/$TEMA}"

  claude -p "$PROMPT" \
    --permission-mode bypassPermissions \
    --output-format text \
    > "$LOGFILE" 2>&1
  EXIT_CODE=$?

  echo "$(date -Iseconds) [loop_temas] '$TEMA' terminou com exit $EXIT_CODE"

  if [ -f "LOOP_STOP" ]; then
    echo "$(date -Iseconds) [loop_temas] LOOP_STOP encontrado -- parando o loop."
    echo "Motivo:"
    cat "LOOP_STOP"
    mv "LOOP_STOP" "$LOG_DIR/LOOP_STOP_${SLUG}.txt"
    break
  fi

  if [ "$EXIT_CODE" -ne 0 ]; then
    echo "$(date -Iseconds) [loop_temas] sessão terminou com erro (exit $EXIT_CODE) e sem LOOP_STOP -- parando por segurança. Veja $LOGFILE."
    break
  fi
done

echo "$(date -Iseconds) [loop_temas] fim."
