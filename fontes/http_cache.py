"""Cliente HTTP com throttle e retry exponencial, e cache atômico em disco.

Compartilhado por fontes/camara.py e fontes/senado.py -- ambas as APIs precisam
da mesma política de throttle/retry e do mesmo formato de cache por arquivo.
"""

import json
import tempfile
import time
from pathlib import Path

import requests

from config.settings import BACKOFF_BASE, MAX_TENTATIVAS, USER_AGENT

_session = requests.Session()
_session.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})


def get_json(url: str, params: dict | None = None, throttle: float = 0.0, timeout: int = 30):
    for tentativa in range(1, MAX_TENTATIVAS + 1):
        resp = _session.get(url, params=params, timeout=timeout)
        if resp.status_code == 429 or resp.status_code >= 500:
            if tentativa == MAX_TENTATIVAS:
                resp.raise_for_status()
            time.sleep(BACKOFF_BASE**tentativa)
            continue
        resp.raise_for_status()
        if throttle:
            time.sleep(throttle)
        return resp.json()
    raise RuntimeError(f"Falha ao buscar {url} após {MAX_TENTATIVAS} tentativas")


def carregar_cache(caminho: Path):
    if caminho.exists():
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    return None


def salvar_cache(caminho: Path, dados) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=caminho.parent, suffix=".tmp")
    with open(fd, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False)
    Path(tmp_path).replace(caminho)
