"""Match tema<->proposição por keyword, em modo abrangente (qualquer keyword bate -> assume o tema)."""

import re

from core.normalize import normalize_text

_cache_regex: dict[str, re.Pattern] = {}


def carregar_dicionario_normalizado(dicionario: dict[str, list[str]]) -> dict[str, list[str]]:
    """Normaliza o dicionário tema->keywords uma única vez (evita normalizar keywords a cada proposição)."""
    return {tema: [normalize_text(kw) for kw in keywords] for tema, keywords in dicionario.items()}


def _keyword_bate(texto_normalizado: str, keyword_normalizada: str) -> bool:
    if not keyword_normalizada:
        return False
    padrao = _cache_regex.get(keyword_normalizada)
    if padrao is None:
        padrao = re.compile(r"\b" + re.escape(keyword_normalizada) + r"\b")
        _cache_regex[keyword_normalizada] = padrao
    return bool(padrao.search(texto_normalizado))


def match_temas_detalhado(
    ementa: str, keywords_oficiais: str | None, dicionario_normalizado: dict[str, list[str]]
) -> dict[str, list[str]]:
    """Para cada tema cuja keyword bate, retorna quais keywords bateram -- serve para
    o usuário revisar rapidamente falsos-positivos (ex.: keyword oficial ruidosa da Câmara)."""
    texto = normalize_text(f"{ementa or ''} {keywords_oficiais or ''}")
    resultado = {}
    for tema, keywords in dicionario_normalizado.items():
        bateram = [kw for kw in keywords if _keyword_bate(texto, kw)]
        if bateram:
            resultado[tema] = bateram
    return resultado


def match_temas(ementa: str, keywords_oficiais: str | None, dicionario_normalizado: dict[str, list[str]]) -> list[str]:
    """Retorna TODOS os temas cuja keyword bate em `ementa`/`keywords_oficiais` (borda de palavra, sem score)."""
    return list(match_temas_detalhado(ementa, keywords_oficiais, dicionario_normalizado).keys())


def normalizar_lista(termos: list[str]) -> list[str]:
    return [normalize_text(t) for t in termos]


def bate_lista(texto: str, termos_normalizados: list[str]) -> bool:
    """Filtro amplo (ex.: 'menciona aviação em algum lugar') -- mesma lógica de borda de palavra."""
    texto_normalizado = normalize_text(texto)
    return any(_keyword_bate(texto_normalizado, termo) for termo in termos_normalizados)
