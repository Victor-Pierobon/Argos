"""Fonte Câmara dos Deputados -- API v2 (dadosabertos.camara.leg.br)."""

from config.settings import CACHE_DIR_CAMARA, CACHE_DIR_DETALHES, CAMARA_API_BASE, CAMARA_ARQUIVOS_BASE, THROTTLE_CAMARA
from fontes.http_cache import carregar_cache, get_json, salvar_cache

_cache_deputados: dict[int, dict] = {}
_cache_ano: dict[int, list[dict]] = {}


def _proposicoes_do_ano(ano: int, refresh: bool = False) -> list[dict]:
    """Baixa o arquivo anual em lote (todas as proposições, todos os tipos, 1 chamada só).

    Já vem com ementa, ementaDetalhada, keywords oficiais e ultimoStatus -- elimina
    paginação e chamadas de detalhe por item para o match inicial (ver HANDOFF.md).
    """
    if not refresh and ano in _cache_ano:
        return _cache_ano[ano]

    cache_path = CACHE_DIR_CAMARA / f"ano_{ano}.json"
    if not refresh:
        cache = carregar_cache(cache_path)
        if cache is not None:
            _cache_ano[ano] = cache
            return cache

    dados = get_json(f"{CAMARA_ARQUIVOS_BASE}/proposicoes-{ano}.json", timeout=180)["dados"]
    salvar_cache(cache_path, dados)
    _cache_ano[ano] = dados
    return dados


def listar_proposicoes(sigla_tipo: str, ano: int, refresh: bool = False) -> list[dict]:
    """Proposições de um tipo/ano, filtradas localmente a partir do arquivo anual em lote."""
    return [p for p in _proposicoes_do_ano(ano, refresh) if p.get("siglaTipo") == sigla_tipo]


def detalhar_proposicao(id_: int, refresh: bool = False) -> dict:
    """GET /proposicoes/{id} -- ementa completa, keywords oficiais e statusProposicao (situação/órgão/relator/data atuais)."""
    cache_path = CACHE_DIR_DETALHES / f"CD_{id_}.json"
    if not refresh:
        cache = carregar_cache(cache_path)
        if cache is not None:
            return cache

    dados = get_json(f"{CAMARA_API_BASE}/proposicoes/{id_}", throttle=THROTTLE_CAMARA)["dados"]
    salvar_cache(cache_path, dados)
    return dados


def listar_autores(id_: int) -> list[dict]:
    """GET /proposicoes/{id}/autores -- nome do autor, sem partido/UF (resolver via resolver_deputado)."""
    return get_json(f"{CAMARA_API_BASE}/proposicoes/{id_}/autores", throttle=THROTTLE_CAMARA)["dados"]


def resolver_deputado(id_dep: int) -> dict | None:
    """GET /deputados/{id} -- partido/UF atuais do deputado, memoizado em processo.

    Devolve None se o id não resolver (ex.: autor de legislatura antiga fora da base
    atual da API) -- não deve interromper o pipeline por causa de um autor não resolvido.
    """
    if id_dep in _cache_deputados:
        return _cache_deputados[id_dep]
    try:
        dados = get_json(f"{CAMARA_API_BASE}/deputados/{id_dep}", throttle=THROTTLE_CAMARA)["dados"]
    except Exception:
        dados = None
    _cache_deputados[id_dep] = dados
    return dados
