"""Download + extração de texto integral (PDF) das proposições.

Chamado para todo o universo de proposições em escopo (ver main.py e
preaquecer_textos.py) -- cache por (casa, id), nunca refeito por tema.
"""

import logging
import time
from io import BytesIO
from pathlib import Path

import requests
from pypdf import PdfReader

from config.settings import BACKOFF_BASE, CACHE_DIR, MAX_TENTATIVAS, USER_AGENT

THROTTLE_TEXTO_INTEGRAL = 0.2

CACHE_DIR_TEXTOS = CACHE_DIR / "textos"

_session = requests.Session()
_session.headers.update({"User-Agent": USER_AGENT})

logging.getLogger("pypdf").setLevel(logging.ERROR)  # silencia warnings tipo "EOF marker not found"


def texto_integral(casa: str, id_: int, url: str | None, refresh: bool = False) -> str:
    """Baixa o PDF (se ainda não estiver em cache) e devolve o texto extraído.

    Retry com backoff só na etapa de rede (download) -- falha transitória de rede
    é real numa rodada de ~96 mil documentos, e sem retry cada uma viraria uma
    lacuna de recall permanente e silenciosa (mesmo padrão de
    fontes/http_cache.py::get_json). Já a etapa de parse do PDF NUNCA é retentada:
    se o download teve sucesso mas o conteúdo não é um PDF válido (achado real:
    alguns documentos antigos são `.doc`, cabeçalho OLE em vez de `%PDF`), o
    resultado do parse é sempre o mesmo -- retentar só re-baixa e falha de novo,
    puro desperdício de tempo (backoff de ~12s por tentativa, em ~7% dos documentos
    na amostra inicial). Devolve string vazia se não houver URL, se a rede falhar
    mesmo após retry, ou se o parse falhar -- não interrompe o pipeline por causa
    de um documento problemático.
    """
    cache_path = CACHE_DIR_TEXTOS / f"{casa}_{id_}.txt"
    if not refresh and cache_path.exists():
        return cache_path.read_text(encoding="utf-8")

    texto = ""
    if url:
        conteudo = None
        for tentativa in range(1, MAX_TENTATIVAS + 1):
            try:
                resp = _session.get(url, timeout=60)
                resp.raise_for_status()
                conteudo = resp.content
                break
            except Exception:
                if tentativa < MAX_TENTATIVAS:
                    time.sleep(BACKOFF_BASE**tentativa)

        if conteudo is not None:
            try:
                reader = PdfReader(BytesIO(conteudo))
                texto = "".join(pagina.extract_text() or "" for pagina in reader.pages)
            except Exception:
                texto = ""
        time.sleep(THROTTLE_TEXTO_INTEGRAL)

    # errors="replace": pypdf ocasionalmente extrai surrogate solto de PDF com encoding
    # corrompido (achado real: um deles matou a rodada em massa inteira, não só aquele
    # documento -- UnicodeEncodeError não capturado no meio de ~96 mil chamadas).
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(texto, encoding="utf-8", errors="replace")
    return texto
