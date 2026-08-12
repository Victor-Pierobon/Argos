"""Fonte Senado Federal -- API Dados Abertos, família /dadosabertos/processo.

O endpoint antigo (/materia/*) está descontinuado (a própria API retorna um bloco
"Descontinuacao" com DataDesativacaoCompleta já vencida) -- não usar.
"""

from config.settings import CACHE_DIR_DETALHES, CACHE_DIR_SENADO, SENADO_API_BASE, THROTTLE_SENADO
from fontes.http_cache import carregar_cache, get_json, salvar_cache


def listar_processos(sigla: str, ano: int, refresh: bool = False) -> list[dict]:
    """GET /dadosabertos/processo?sigla=&ano= -- sem paginação, um call já traz tudo. Usa cache em disco."""
    cache_path = CACHE_DIR_SENADO / f"{sigla}_{ano}.json"
    if not refresh:
        cache = carregar_cache(cache_path)
        if cache is not None:
            return cache

    dados = get_json(
        f"{SENADO_API_BASE}/processo",
        params={"sigla": sigla, "ano": ano, "casa": "SF"},
        throttle=THROTTLE_SENADO,
    )
    salvar_cache(cache_path, dados)
    return dados


def detalhar_processo(id_: int, refresh: bool = False) -> dict:
    """GET /dadosabertos/processo/{id} -- autoria estruturada (partido/UF) e colegiado atual, sem calls extras."""
    cache_path = CACHE_DIR_DETALHES / f"SF_{id_}.json"
    if not refresh:
        cache = carregar_cache(cache_path)
        if cache is not None:
            return cache

    dados = get_json(f"{SENADO_API_BASE}/processo/{id_}", throttle=THROTTLE_SENADO)
    salvar_cache(cache_path, dados)
    return dados


def relator_atual(id_processo: int) -> dict | None:
    """GET /dadosabertos/processo/relatoria?idProcesso= -- relator atual = entrada com dataDestituicao nulo."""
    relatorias = get_json(
        f"{SENADO_API_BASE}/processo/relatoria",
        params={"idProcesso": id_processo},
        throttle=THROTTLE_SENADO,
    )
    for relatoria in relatorias:
        if relatoria.get("dataDestituicao") is None:
            return relatoria
    return None
