"""Fonte Senado Federal -- API Dados Abertos, família /dadosabertos/processo.

O endpoint antigo (/materia/*) está descontinuado (a própria API retorna um bloco
"Descontinuacao" com DataDesativacaoCompleta já vencida) -- não usar.
"""

from config.settings import CACHE_DIR_DETALHES, CACHE_DIR_SENADO, SENADO_API_BASE, THROTTLE_SENADO
from fontes.http_cache import carregar_cache, get_json, salvar_cache


def listar_processos(sigla: str, ano: int, casa: str = "SF", refresh: bool = False) -> list[dict]:
    """GET /dadosabertos/processo?sigla=&ano=&casa= -- sem paginação, um call já traz tudo. Usa cache em disco.

    casa="SF" (padrão) pra matérias do Senado; casa="CN" pra vetos presidenciais
    (deliberados em sessão conjunta do Congresso Nacional -- casa="SF" devolve vazio
    para sigla="VET", confirmado ao vivo). Nome de cache inclui a casa quando não é
    o padrão, pra não colidir com siglas que também existem do lado SF.
    """
    cache_path = CACHE_DIR_SENADO / (f"{sigla}_{ano}.json" if casa == "SF" else f"{casa}_{sigla}_{ano}.json")
    if not refresh:
        cache = carregar_cache(cache_path)
        if cache is not None:
            return cache

    dados = get_json(
        f"{SENADO_API_BASE}/processo",
        params={"sigla": sigla, "ano": ano, "casa": casa},
        throttle=THROTTLE_SENADO,
    )
    salvar_cache(cache_path, dados)
    return dados


def detalhar_processo(id_: int, casa: str = "SF", refresh: bool = False) -> dict:
    """GET /dadosabertos/processo/{id} -- autoria estruturada (partido/UF) e colegiado atual, sem calls extras."""
    cache_path = CACHE_DIR_DETALHES / f"{casa}_{id_}.json"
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
