"""Lê CHECKLIST_TEMAS.md e imprime o nome do próximo tema pendente ([ ]), na ordem
da tabela. Não imprime nada (saída vazia) se não houver tema pendente.

Usado pelo driver `loop_temas.sh` para decidir o que processar em cada sessão --
não há arquivo de progresso separado, o próprio checklist é o estado.
"""

import re
import sys
from pathlib import Path

CHECKLIST = Path(__file__).resolve().parent.parent / "CHECKLIST_TEMAS.md"

LINHA_RE = re.compile(r"^\|\s*\[ \]\s*\|\s*(.+?)\s*\|\s*\d+\s*\|\s*$")


def proximo_tema() -> str | None:
    for linha in CHECKLIST.read_text(encoding="utf-8").splitlines():
        m = LINHA_RE.match(linha)
        if m:
            return m.group(1).strip()
    return None


if __name__ == "__main__":
    tema = proximo_tema()
    if tema:
        sys.stdout.write(tema)
    sys.exit(0)
