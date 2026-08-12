"""Normalização de texto para match robusto a acento/caixa/espaçamento."""

import re
import unicodedata


def normalize_text(texto: str | None) -> str:
    if not texto:
        return ""
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = texto.lower()
    return re.sub(r"\s+", " ", texto).strip()
