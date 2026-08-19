"""Configuração central: escopo temporal, tipos de proposição por fonte, throttle e caminhos."""

from pathlib import Path

# --- Escopo temporal ---
ANOS_COMPLETO = list(range(2015, 2027))
ANOS = ANOS_COMPLETO

# --- Tipos de proposição buscados na Câmara ---
# Projetos de lei: siglas cuja numeração é da própria Câmara (evita etiquetar CASA errado -- ver dedup).
TIPOS_CAMARA_PROJETOS = ["PL", "PLP", "PEC", "MPV", "PDL", "PDC", "PLV"]
# Requerimentos de informação: instrumento só da Câmara (RIC não existe como sigla no Senado).
TIPOS_CAMARA_REQUERIMENTOS = ["RIC"]
# Mensagens presidenciais: como submete tratados internacionais (ex.: acordos bilaterais/
# multilaterais de aviação) ao Congresso -- documento irmão do PDL/PDC que aprova o
# tratado, com ementa igual/quase igual. Adicionado em 2026-08-12 depois de descobrir que
# CD|MSC 1253/2024 (Acordo OMC de Comércio de Aeronaves Civis) estava na base manual mas
# nunca era encontrado pelo pipeline por falta desse tipo no escopo -- ver HANDOFF.md.
TIPOS_CAMARA_MENSAGENS = ["MSC"]
TIPOS_CAMARA = TIPOS_CAMARA_PROJETOS + TIPOS_CAMARA_REQUERIMENTOS + TIPOS_CAMARA_MENSAGENS

# --- Tipos de proposição buscados no Senado, por ano ---
# PLS/PDC/PDS/PLC foram descontinuadas em 2018-12-31; PDL (unificado) começou em 2018-08-02.
# REQ ("Requerimento") é o equivalente Senado do RIC da Câmara, sempre ativo.
_SIGLAS_SENADO_ATIVAS_SEMPRE = ["PL", "PLP", "PEC", "MPV", "PLV", "PLN", "REQ"]
_SIGLAS_SENADO_ANTIGAS_ATE_2018 = ["PLS", "PDC", "PDS", "PLC"]
_SIGLAS_SENADO_NOVAS_DESDE_2019 = ["PDL"]


def _siglas_senado_do_ano(ano: int) -> list[str]:
    if ano <= 2018:
        return _SIGLAS_SENADO_ATIVAS_SEMPRE + _SIGLAS_SENADO_ANTIGAS_ATE_2018
    return _SIGLAS_SENADO_ATIVAS_SEMPRE + _SIGLAS_SENADO_NOVAS_DESDE_2019


TIPOS_SENADO_POR_ANO = {ano: _siglas_senado_do_ano(ano) for ano in ANOS_COMPLETO}

# --- Prefixos de casa usados em "Chave Proposição" (CASA|TIPO NUM/ANO) ---
CASA_CAMARA = "CD"
CASA_SENADO = "SF"
CASA_CONGRESSO = "CN"

# --- Vetos presidenciais ---
# Vetos (totais/parciais) a projetos de lei são deliberados em sessão conjunta do
# Congresso Nacional, não em Câmara ou Senado isoladamente -- a API do Senado só os
# devolve com casa="CN" (confirmado ao vivo, sigla="VET"; casa="SF" devolve vazio).
# Sem campo "objetivo" (mesma ausência do REQ) -- não há risco de duplicidade
# Câmara/Senado a filtrar, um veto só existe uma vez, na sessão conjunta.
TIPOS_CONGRESSO_POR_ANO = {ano: ["VET"] for ano in ANOS_COMPLETO}

# --- Throttle / retry ---
THROTTLE_CAMARA = 0.3  # segundos entre chamadas paginadas
THROTTLE_SENADO = 0.5
MAX_TENTATIVAS = 5
BACKOFF_BASE = 1.5  # segundos, multiplicado exponencialmente a cada retry

# --- Caminhos ---
BASE_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = BASE_DIR / "cache"
CACHE_DIR_CAMARA = CACHE_DIR / "camara"
CACHE_DIR_SENADO = CACHE_DIR / "senado"
CACHE_DIR_DETALHES = CACHE_DIR / "detalhes"

BASE_XLSX_PATH = BASE_DIR / "Monitoramento_Consolidado.xlsx"
KEYWORDS_PATH = BASE_DIR / "config" / "keywords.json"

# --- Termos p/ a coluna "Menciona ANAC?" (E lógico, no estilo das buscas do SIGALEI) ---
# Usado depois do match do tema, pra marcar quem também cita a agência nominalmente --
# a curadoria decide caso a caso, por tema, se isso é exigido pra entrar na planilha
# definitiva (ver HANDOFF.md, seção "Uma saída por rodada").
TERMOS_ANAC = ["ANAC", "Agência Nacional de Aviação Civil"]

# --- Termos p/ a coluna "Menciona contexto de aviação?" (E lógico, mais amplo que
# TERMOS_ANAC) --- pensado pra temas cujas keywords são genéricas (ex.: "Acessibilidade":
# "deficiência"/"obesidade"/"PCD" batem em muita coisa fora do escopo de aviação) onde
# exigir a citação literal da sigla "ANAC" descarta a maioria dos casos reais (medido na
# base curada: 73% das linhas reais de "Acessibilidade" citam contexto de aviação na
# ementa, só 10% citam "ANAC" nominalmente -- ver HANDOFF.md). Inclui variações de
# gênero/número porque bate_lista() usa borda de palavra nos dois lados (não pega prefixo).
TERMOS_AVIACAO = [
    "ANAC", "Agência Nacional de Aviação Civil", "INFRAERO",
    "aeroporto", "aeroportos", "aeroportuário", "aeroportuária", "aeroportuários", "aeroportuárias",
    "aeronave", "aeronaves", "aeronáutica", "aeronáutico",
    "aéreo", "aérea", "aéreos", "aéreas",
    "aeroviário", "aeroviária", "aeroviários", "aeroviárias",
    "aeródromo", "aeródromos",
    "aviação",
    "voo", "voos",
    "embarque", "embarques",
    "tripulação", "tripulações",
    "companhia aérea", "companhias aéreas",
    "transporte aéreo", "transporte aeroviário",
    "passagem aérea", "passagens aéreas",
    "piloto", "pilotos",
    "comissário de bordo", "comissária de bordo",
]

# --- APIs ---
CAMARA_API_BASE = "https://dadosabertos.camara.leg.br/api/v2"
CAMARA_ARQUIVOS_BASE = "https://dadosabertos.camara.leg.br/arquivos/proposicoes/json"
SENADO_API_BASE = "https://legis.senado.leg.br/dadosabertos"

USER_AGENT = "aspar-monitoramento-anac/0.1 (script interno de apoio; contato: victor.pierobon@proton.me)"
