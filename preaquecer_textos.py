"""Pré-aquece cache/textos/ com o texto integral de TODAS as proposições do universo
em escopo (Câmara 8 tipos + Senado objetivo=Iniciadora, exceto REQ que entra sempre
-- ver _itens_senado + vetos presidenciais via Congresso Nacional, 2015-2026) -- ver
HANDOFF.md, seção 1-B. Roda uma vez só; documentos já cacheados são pulados
automaticamente (texto_integral() checa o cache antes de baixar). Seguro de
interromper e retomar a qualquer momento -- nada é perdido, cada documento é salvo
assim que é baixado.

Uso: python3 preaquecer_textos.py
"""

import time

from config.settings import (
    ANOS,
    CASA_CAMARA,
    CASA_CONGRESSO,
    CASA_SENADO,
    TIPOS_CAMARA,
    TIPOS_CONGRESSO_POR_ANO,
    TIPOS_SENADO_POR_ANO,
)
from fontes.camara import listar_proposicoes
from fontes.senado import listar_processos
from fontes.texto_integral import CACHE_DIR_TEXTOS, texto_integral

LOG_A_CADA = 200


def _itens_camara():
    for ano in ANOS:
        for sigla_tipo in TIPOS_CAMARA:
            for prop in listar_proposicoes(sigla_tipo, ano):
                yield CASA_CAMARA, prop["id"], prop.get("urlInteiroTeor")


def _itens_senado():
    """REQ nunca tem objetivo preenchido pela API do Senado (confirmado: 100% dos
    ~10.400 REQ têm objetivo=None, nunca "Iniciadora") -- aplicar o filtro a esse tipo
    zerava REQ do universo pré-aquecido inteiro. Também confirmado que nenhum REQ tem
    autoria "Câmara dos Deputados" (são sempre originados por Senador/comissão), então
    o risco de duplicidade que o filtro evita para PL/PEC/etc. não existe para REQ."""
    for ano in ANOS:
        for sigla in TIPOS_SENADO_POR_ANO[ano]:
            for proc in listar_processos(sigla, ano):
                if sigla != "REQ" and proc.get("objetivo") != "Iniciadora":
                    continue
                yield CASA_SENADO, proc["id"], proc.get("urlDocumento")


def _itens_congresso():
    """Vetos presidenciais (sigla VET) são deliberados em sessão conjunta do Congresso
    Nacional -- só existem sob casa="CN" na API do Senado (casa="SF" devolve vazio,
    confirmado ao vivo). Sem campo objetivo (mesma ausência do REQ) e sem risco de
    duplicidade Câmara/Senado (um veto só existe uma vez)."""
    for ano in ANOS:
        for sigla in TIPOS_CONGRESSO_POR_ANO[ano]:
            for proc in listar_processos(sigla, ano, casa=CASA_CONGRESSO):
                yield CASA_CONGRESSO, proc["id"], proc.get("urlDocumento")


if __name__ == "__main__":
    itens = list(_itens_camara()) + list(_itens_senado()) + list(_itens_congresso())
    total = len(itens)
    print(f"Universo total: {total} proposições (Câmara + Senado Iniciadora + REQ + vetos do Congresso).")

    inicio = time.monotonic()
    baixados_nesta_rodada = 0
    for i, (casa, id_, url) in enumerate(itens, start=1):
        ja_tinha_cache = (CACHE_DIR_TEXTOS / f"{casa}_{id_}.txt").exists()
        try:
            texto_integral(casa, id_, url)
        except Exception as e:
            # Uma rodada de ~96 mil documentos reais vai encontrar coisa inesperada
            # (achado real: um PDF corrompido matou a rodada inteira antes desse try --
            # não deixar um documento problemático interromper os outros 95 mil).
            print(f"[{i}/{total}] FALHA em {casa}_{id_} (sem retry, seguindo): {e!r}")
            continue
        if not ja_tinha_cache:
            baixados_nesta_rodada += 1

        if i % LOG_A_CADA == 0 or i == total:
            decorrido = time.monotonic() - inicio
            taxa = baixados_nesta_rodada / decorrido if decorrido > 0 else 0
            restantes = total - i
            eta_s = restantes / taxa if taxa > 0 else float("inf")
            print(
                f"[{i}/{total}] baixados nesta rodada: {baixados_nesta_rodada} | "
                f"decorrido: {decorrido/60:.1f}min | ETA: {eta_s/60:.1f}min"
            )

    print(f"Concluído: {total} proposições processadas, {baixados_nesta_rodada} baixadas nesta rodada.")
