"""Cruza proposições novas contra a base atual via 'Chave Proposição', para marcar duplicidade.

CD|/SF|/CN| são comparáveis -- as demais (MPOR|, PUB|, ...) são casas de
fluxo interno/SEI sem equivalente 1:1 nas APIs legislativas. CN| (Congresso
Nacional) cobre vetos presidenciais, deliberados em sessão conjunta.
"""

import openpyxl

_CASAS_VALIDAS = ("CD|", "SF|", "CN|")


def carregar_chaves_existentes(xlsx_path: str) -> set[str]:
    wb = openpyxl.load_workbook(xlsx_path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    linhas = ws.iter_rows(values_only=True)
    header = next(linhas)
    idx_chave = header.index("Chave Proposição")
    chaves = set()
    for linha in linhas:
        chave = linha[idx_chave]
        if chave and str(chave).startswith(_CASAS_VALIDAS):
            chaves.add(str(chave))
    return chaves


def montar_chave(casa: str, tipo: str, numero: int, ano: int) -> str:
    return f"{casa}|{tipo} {numero}/{ano}"


def ja_monitorado(chave: str, chaves_existentes: set[str]) -> bool:
    return chave in chaves_existentes
