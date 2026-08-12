"""Monta o DataFrame de saída no layout de 48 colunas idêntico ao Monitoramento_Consolidado.xlsx.

Colunas não-deriváveis da API (fluxo interno SEI e análise manual) ficam em branco.
Duas colunas são adicionadas ao final (fora das 48 originais): "Origem" e
"Já estava no monitoramento?" -- necessárias para o propósito do próprio script
(mostrar o que a base atual deixa de fora) e propostas desde a primeira versão do
plano; a colar na base atual, essas duas colunas ficam de fora dela.
"""

from datetime import date, datetime

import pandas as pd


def _parse_data(valor: str | None) -> date | datetime | None:
    """Converte string ISO (data ou data+hora) em objeto real, para o Excel tratar como data (ordenável/filtrável)."""
    if not valor:
        return None
    try:
        return datetime.fromisoformat(valor)
    except ValueError:
        return None

HEADER_48 = [
    "Grau de Impacto", "Impacto", "RecebimentoASPAR", "EncaminhamentoÁREAS",
    "Status deEncaminhamento", "Prazo", "Resposta", "Dias Corridos", "Ementa",
    "Diversidades", "Observação", "Explicação da Ementa", "Partido", "UF",
    "Subtema", "ApresentadoANAC", "Local/Comissão", "Relator", "Situação Atual",
    "DataUltimaMovimentacao", "Argumento/Observação", "Ultima atualização na planilha",
    "Processo", "Demandante", "Posicionamento", "Tipos", "Autor da Proposição",
    "Proposição", "Tema", "Chave Proposição", "DataReferencia", "AnoReferencia",
    "Classe Posicionamento", "Áreas", "Chave Monitoramento", "Chave Parlamentar",
    "Autor Parlamentar Tratado", "Total Proposições", "Período Prazo",
    "Mês Prazo (Nº)", "Mês Prazo (Nome)", "Número", "Ano", "InteracaoTema",
    "InteracaoParlamentar", "Proximidade", "Interlocucao", "Column24",
]

COLUNA_ORIGEM = "Origem"
COLUNA_JA_MONITORADO = "Já estava no monitoramento?"
COLUNA_KEYWORDS = "Keywords que bateram (debug)"
COLUNA_MENCIONA_ANAC = "Menciona ANAC?"
COLUNA_MENCIONA_AVIACAO = "Menciona contexto de aviação?"
COLUNAS_SAIDA = [COLUNA_ORIGEM] + HEADER_48 + [
    COLUNA_JA_MONITORADO, COLUNA_KEYWORDS, COLUNA_MENCIONA_ANAC, COLUNA_MENCIONA_AVIACAO,
]


def montar_linha(
    *,
    origem: str,
    tema: str,
    tipo: str,
    numero: int,
    ano: int,
    ementa: str | None,
    autor: str | None,
    partido: str | None,
    uf: str | None,
    situacao_atual: str | None,
    local_comissao: str | None,
    relator: str | None,
    data_ultima_movimentacao: str | None,
    chave_proposicao: str,
    data_referencia: str | None,
    ano_referencia: int | None,
    ja_monitorado: bool,
    keywords_batidas: list[str] | None = None,
    menciona_anac: bool = False,
    menciona_aviacao: bool = False,
) -> dict:
    linha = dict.fromkeys(HEADER_48)
    linha.update(
        {
            "Ementa": ementa,
            "Partido": partido,
            "UF": uf,
            "Local/Comissão": local_comissao,
            "Relator": relator,
            "Situação Atual": situacao_atual,
            "DataUltimaMovimentacao": _parse_data(data_ultima_movimentacao),
            "Tipos": tipo,
            "Autor da Proposição": autor,
            "Proposição": f"{tipo} {numero}/{ano}",
            "Tema": tema,
            "Chave Proposição": chave_proposicao,
            "DataReferencia": _parse_data(data_referencia),
            "AnoReferencia": ano_referencia,
            "Número": numero,
            "Ano": ano,
        }
    )
    linha[COLUNA_ORIGEM] = origem
    linha[COLUNA_JA_MONITORADO] = ja_monitorado
    linha[COLUNA_KEYWORDS] = ", ".join(keywords_batidas) if keywords_batidas else None
    linha[COLUNA_MENCIONA_ANAC] = menciona_anac
    linha[COLUNA_MENCIONA_AVIACAO] = menciona_aviacao
    return linha


def exportar_xlsx(linhas: list[dict], out_path: str) -> None:
    df = pd.DataFrame(linhas).reindex(columns=COLUNAS_SAIDA)
    df.to_excel(out_path, index=False)
