"""Orquestra a busca de proposições ANAC nas APIs da Câmara e do Senado.

Uso: python3 main.py "<Tema>" (nome exato de uma chave em config/keywords.json).
Processa só o tema pedido -- não reprocessa/duplica temas já resolvidos em rodadas
anteriores. O cache em disco (cache/) é theme-agnostic e nunca é limpo entre temas:
guarda as listas anuais de proposições e o texto integral extraído por proposição,
reaproveitados por todos os 125 temas (ver HANDOFF.md, achado #4).

Cada tema em config/keywords.json é um objeto {"status": ..., "keywords": [...]}.
`status` vale "em_andamento" (padrão pra tema novo, ainda não conferido/adicionado
à planilha definitiva) ou "concluido" (já revisado e mesclado em
Monitoramento_ANAC_Definitivo.xlsx -- ver HANDOFF.md, seção "Padrão operacional:
status por tema"). Rodar main.py num tema "concluido" pára com erro por padrão
(evita reprocessar/duplicar por engano); passe --force como segundo argumento pra
rodar mesmo assim (ex.: keywords do tema mudaram e precisa gerar de novo).
"""

import json
import sys
import unicodedata

from config.settings import (
    ANOS,
    BASE_XLSX_PATH,
    CASA_CAMARA,
    CASA_CONGRESSO,
    CASA_SENADO,
    KEYWORDS_PATH,
    TERMOS_ANAC,
    TERMOS_AVIACAO,
    TIPOS_CAMARA,
    TIPOS_CONGRESSO_POR_ANO,
    TIPOS_SENADO_POR_ANO,
)
from core.build_output import exportar_xlsx, montar_linha
from core.dedup import carregar_chaves_existentes, ja_monitorado, montar_chave
from core.match import bate_lista, carregar_dicionario_normalizado, match_temas_detalhado, normalizar_lista
from fontes.camara import detalhar_proposicao, listar_autores, listar_proposicoes, resolver_deputado
from fontes.senado import detalhar_processo, listar_processos, relator_atual
from fontes.texto_integral import texto_integral


def coletar_candidatos_camara(
    dicionario_normalizado: dict[str, list[str]], anac_normalizado: list[str], aviacao_normalizado: list[str]
) -> list[dict]:
    """Casa o tema sempre contra ementa+ementaDetalhada+keywords+texto integral juntos,
    para toda proposição do universo em escopo -- sem filtro/gate (ver HANDOFF.md,
    seção 1-B: universo real é ~97.738 proposições, viável baixar/cachear tudo uma vez)."""
    candidatos = []
    for ano in ANOS:
        for sigla_tipo in TIPOS_CAMARA:
            proposicoes = listar_proposicoes(sigla_tipo, ano)
            for prop in proposicoes:
                texto_curto = f"{prop.get('ementa') or ''} {prop.get('ementaDetalhada') or ''} {prop.get('keywords') or ''}"
                texto_pdf = texto_integral(CASA_CAMARA, prop["id"], prop.get("urlInteiroTeor"))
                texto_completo = f"{texto_curto} {texto_pdf}"
                temas_kw = match_temas_detalhado(texto_completo, None, dicionario_normalizado)
                if temas_kw:
                    candidatos.append(
                        {
                            "origem": "Câmara",
                            "temas_kw": temas_kw,
                            "proposicao": prop,
                            "menciona_anac": bate_lista(texto_completo, anac_normalizado),
                            "menciona_aviacao": bate_lista(texto_completo, aviacao_normalizado),
                        }
                    )
    return candidatos


def coletar_candidatos_senado(
    dicionario_normalizado: dict[str, list[str]],
    anac_normalizado: list[str],
    aviacao_normalizado: list[str],
    *,
    casa: str = CASA_SENADO,
    tipos_por_ano: dict[int, list[str]] = TIPOS_SENADO_POR_ANO,
    origem: str = "Senado",
) -> list[dict]:
    """Mesma lógica sempre-roda-contra-texto-completo do lado Câmara.

    Também usada para vetos presidenciais (casa=CASA_CONGRESSO, tipos_por_ano=
    TIPOS_CONGRESSO_POR_ANO) -- mesmo formato de resposta da API (/dadosabertos/
    processo), só muda o parâmetro casa e a sigla.

    Mantém só objetivo="Iniciadora" (quando casa=SF): mesmo filtrando por casa=SF, a
    API devolve também proposições nascidas na Câmara e só em revisão no Senado
    (objetivo="Revisora"/"Substitutivo"/"Emenda", autoria="Câmara dos Deputados"),
    sob o número de origem da Câmara -- incluir essas aqui etiquetaria a Chave
    Proposição como SF| quando a base atual (e a própria origem real) usa CD|. Ex.
    real encontrado no piloto: PL 5031/2024 aparece nos dois lados; do lado Senado
    vem como objetivo="Revisora".

    Exceção: REQ (casa=SF) e VET (casa=CN) nunca têm objetivo preenchido pela API
    (confirmado ao vivo para os dois) -- aplicar o filtro a esses tipos zerava o
    tipo inteiro, silenciosamente. Também confirmado que nenhum tem autoria "Câmara
    dos Deputados" (REQ é sempre originado por Senador/comissão; VET é sempre
    Presidência da República, deliberado uma única vez em sessão conjunta -- não
    existe versão "Câmara" de um veto), então o risco de duplicidade que o filtro
    evita para PL/PEC/etc. não existe para nenhum dos dois -- podem entrar sem essa
    checagem.
    """
    candidatos = []
    for ano in ANOS:
        for sigla in tipos_por_ano[ano]:
            processos = listar_processos(sigla, ano, casa=casa)
            for proc in processos:
                if sigla not in ("REQ", "VET") and proc.get("objetivo") != "Iniciadora":
                    continue
                texto_curto = proc.get("ementa") or ""
                texto_pdf = texto_integral(casa, proc["id"], proc.get("urlDocumento"))
                texto_completo = f"{texto_curto} {texto_pdf}"
                temas_kw = match_temas_detalhado(texto_completo, None, dicionario_normalizado)
                if temas_kw:
                    candidatos.append(
                        {
                            "origem": origem,
                            "casa": casa,
                            "temas_kw": temas_kw,
                            "proposicao": proc,
                            "menciona_anac": bate_lista(texto_completo, anac_normalizado),
                            "menciona_aviacao": bate_lista(texto_completo, aviacao_normalizado),
                        }
                    )
    return candidatos


def _autor_principal_camara(id_: int) -> dict | None:
    autores = listar_autores(id_)
    if not autores:
        return None
    return next((a for a in autores if a.get("proponente") == 1), autores[0])


def _id_da_uri(uri: str | None) -> int | None:
    if not uri:
        return None
    return int(uri.rstrip("/").split("/")[-1])


def enriquecer_camara(prop: dict) -> dict:
    """Detalhe + autor + partido/UF do deputado. statusProposicao já cobre situação/órgão/relator/data."""
    detalhe = detalhar_proposicao(prop["id"])
    autor_principal = _autor_principal_camara(prop["id"])
    autor_nome = autor_principal["nome"] if autor_principal else None

    partido = uf = None
    id_dep = _id_da_uri(autor_principal["uri"]) if autor_principal else None
    if id_dep is not None:
        dep = resolver_deputado(id_dep)
        if dep is not None:
            partido = dep["ultimoStatus"]["siglaPartido"]
            uf = dep["ultimoStatus"]["siglaUf"]

    status = detalhe.get("statusProposicao") or {}
    relator = None
    id_relator = _id_da_uri(status.get("uriUltimoRelator"))
    if id_relator is not None:
        dep_relator = resolver_deputado(id_relator)
        relator = dep_relator["ultimoStatus"]["nome"] if dep_relator is not None else None

    data_movimentacao = status.get("dataHora")
    data_referencia = (data_movimentacao or detalhe.get("dataApresentacao") or "")[:10] or None
    ano_referencia = int(data_referencia[:4]) if data_referencia else None

    return {
        "ementa": detalhe.get("ementa"),
        "autor": autor_nome,
        "partido": partido,
        "uf": uf,
        "situacao_atual": status.get("descricaoSituacao"),
        "local_comissao": status.get("siglaOrgao"),
        "relator": relator,
        "data_ultima_movimentacao": data_movimentacao,
        "data_referencia": data_referencia,
        "ano_referencia": ano_referencia,
        "keywords_oficiais": detalhe.get("keywords"),
    }


def enriquecer_senado(proc: dict, casa: str = CASA_SENADO) -> dict:
    """Detalhe já traz autoria estruturada (partido/UF) e colegiado atual; relator é call à parte."""
    detalhe = detalhar_processo(proc["id"], casa=casa)
    autoria = detalhe.get("autoriaIniciativa") or []
    autor_principal = autoria[0] if autoria else None

    autuacoes = detalhe.get("autuacoes") or []
    autuacao_principal = autuacoes[0] if autuacoes else {}

    relatoria = relator_atual(proc["id"])

    data_movimentacao = detalhe.get("dataSituacaoAtual")
    data_apresentacao = detalhe.get("documento", {}).get("dataApresentacao")
    data_referencia = (data_movimentacao or data_apresentacao or "")[:10] or None
    ano_referencia = int(data_referencia[:4]) if data_referencia else None

    return {
        "ementa": (detalhe.get("conteudo") or {}).get("ementa") or proc.get("ementa"),
        "autor": autor_principal.get("autor") if autor_principal else None,
        "partido": autor_principal.get("siglaPartido") if autor_principal else None,
        "uf": autor_principal.get("uf") if autor_principal else None,
        "situacao_atual": detalhe.get("situacaoAtual"),
        "local_comissao": autuacao_principal.get("siglaColegiadoControleAtual"),
        "relator": relatoria["nomeParlamentar"] if relatoria else None,
        "data_ultima_movimentacao": data_movimentacao,
        "data_referencia": data_referencia,
        "ano_referencia": ano_referencia,
        "keywords_oficiais": None,
    }


def montar_linhas(
    candidatos_camara: list[dict],
    candidatos_senado: list[dict],
    chaves_existentes: set[str],
) -> list[dict]:
    linhas = []
    for c in candidatos_camara:
        prop = c["proposicao"]
        dados = enriquecer_camara(prop)
        chave = montar_chave(CASA_CAMARA, prop["siglaTipo"], prop["numero"], prop["ano"])
        for tema, keywords_batidas in c["temas_kw"].items():
            linhas.append(
                montar_linha(
                    origem=c["origem"],
                    tema=tema,
                    tipo=prop["siglaTipo"],
                    numero=prop["numero"],
                    ano=prop["ano"],
                    ementa=dados["ementa"],
                    autor=dados["autor"],
                    partido=dados["partido"],
                    uf=dados["uf"],
                    situacao_atual=dados["situacao_atual"],
                    local_comissao=dados["local_comissao"],
                    relator=dados["relator"],
                    data_ultima_movimentacao=dados["data_ultima_movimentacao"],
                    chave_proposicao=chave,
                    data_referencia=dados["data_referencia"],
                    ano_referencia=dados["ano_referencia"],
                    ja_monitorado=ja_monitorado(chave, chaves_existentes),
                    keywords_batidas=keywords_batidas,
                    menciona_anac=c["menciona_anac"],
                    menciona_aviacao=c["menciona_aviacao"],
                )
            )

    for c in candidatos_senado:
        proc = c["proposicao"]
        casa = c.get("casa", CASA_SENADO)
        dados = enriquecer_senado(proc, casa=casa)
        # Alguns tipos (ex.: REQ) vêm como "REQ 6/2024 - CCJ" (sufixo de colegiado) e sem
        # campo "ano" próprio -- extrai número e ano sempre de `identificacao`, que é
        # consistente em todos os tipos, em vez de confiar em `proc["ano"]`.
        tipo, numero_ano = proc["identificacao"].split(" ", 1)
        numero = int(numero_ano.split("/")[0])
        ano = int(numero_ano.split("/")[1].split()[0])
        chave = montar_chave(casa, tipo, numero, ano)
        for tema, keywords_batidas in c["temas_kw"].items():
            linhas.append(
                montar_linha(
                    origem=c["origem"],
                    tema=tema,
                    tipo=tipo,
                    numero=numero,
                    ano=ano,
                    ementa=dados["ementa"],
                    autor=dados["autor"],
                    partido=dados["partido"],
                    uf=dados["uf"],
                    situacao_atual=dados["situacao_atual"],
                    local_comissao=dados["local_comissao"],
                    relator=dados["relator"],
                    data_ultima_movimentacao=dados["data_ultima_movimentacao"],
                    chave_proposicao=chave,
                    data_referencia=dados["data_referencia"],
                    ano_referencia=dados["ano_referencia"],
                    ja_monitorado=ja_monitorado(chave, chaves_existentes),
                    keywords_batidas=keywords_batidas,
                    menciona_anac=c["menciona_anac"],
                    menciona_aviacao=c["menciona_aviacao"],
                )
            )
    return linhas


def _slug(tema: str) -> str:
    """Ex.: 'Acidentes Aéreos' -> 'AcidentesAereos' (sem acento, sem espaço/pontuação, mesma capitalização)."""
    sem_acento = unicodedata.normalize("NFKD", tema).encode("ascii", "ignore").decode("ascii")
    return "".join(ch for ch in sem_acento if ch.isalnum())


if __name__ == "__main__":
    FLAGS_VALIDAS = {"--force", "--exigir-anac", "--exigir-aviacao"}
    if len(sys.argv) < 2 or not set(sys.argv[2:]) <= FLAGS_VALIDAS:
        sys.exit(
            'Uso: python3 main.py "<Tema>" [--force] [--exigir-anac] [--exigir-aviacao] '
            "(nome exato de uma chave em config/keywords.json)"
        )
    tema_alvo = sys.argv[1]
    flags = set(sys.argv[2:])
    force = "--force" in flags
    exigir_anac = "--exigir-anac" in flags
    exigir_aviacao = "--exigir-aviacao" in flags

    dicionario_completo = json.load(open(KEYWORDS_PATH, encoding="utf-8"))
    if tema_alvo not in dicionario_completo:
        sys.exit(f'Tema "{tema_alvo}" não está em {KEYWORDS_PATH} -- adicione as keywords antes de rodar.')
    entrada_tema = dicionario_completo[tema_alvo]
    if entrada_tema.get("status") == "concluido" and not force:
        sys.exit(
            f'Tema "{tema_alvo}" já está marcado "concluido" em {KEYWORDS_PATH} '
            "(já mesclado na planilha definitiva) -- rode com --force se quiser reprocessar mesmo assim."
        )
    dicionario = {tema_alvo: entrada_tema["keywords"]}

    dicionario_normalizado = carregar_dicionario_normalizado(dicionario)
    anac_normalizado = normalizar_lista(TERMOS_ANAC)
    aviacao_normalizado = normalizar_lista(TERMOS_AVIACAO)

    candidatos_camara = coletar_candidatos_camara(dicionario_normalizado, anac_normalizado, aviacao_normalizado)
    candidatos_senado = coletar_candidatos_senado(dicionario_normalizado, anac_normalizado, aviacao_normalizado)
    candidatos_senado += coletar_candidatos_senado(
        dicionario_normalizado,
        anac_normalizado,
        aviacao_normalizado,
        casa=CASA_CONGRESSO,
        tipos_por_ano=TIPOS_CONGRESSO_POR_ANO,
        origem="Congresso Nacional (veto)",
    )
    print(f"Candidatos Câmara: {len(candidatos_camara)} | Candidatos Senado+Congresso: {len(candidatos_senado)}")

    # --exigir-anac filtra ANTES do enriquecimento (que faz várias chamadas de API por
    # candidato, com throttle) -- pra temas amplos/ruidosos onde a curadoria já decidiu
    # que só interessa quem cita ANAC nominalmente, isso evita gastar tempo de rede
    # enriquecendo linhas que seriam descartadas de qualquer forma (ver HANDOFF.md).
    if exigir_anac:
        antes_camara, antes_senado = len(candidatos_camara), len(candidatos_senado)
        candidatos_camara = [c for c in candidatos_camara if c["menciona_anac"]]
        candidatos_senado = [c for c in candidatos_senado if c["menciona_anac"]]
        print(
            f"--exigir-anac: Câmara {antes_camara}->{len(candidatos_camara)} | "
            f"Senado {antes_senado}->{len(candidatos_senado)}"
        )

    # --exigir-aviacao é mais permissivo que --exigir-anac: exige contexto de aviação
    # (aeroporto/aeronave/voo/aéreo/embarque/etc.), não a citação nominal da agência --
    # criado depois que a base curada de "Acessibilidade" mostrou que exigir "ANAC"
    # descartava ~90% dos casos reais (a maioria fala de aeroporto/avião sem nomear a
    # agência). Ver config/settings.py::TERMOS_AVIACAO.
    if exigir_aviacao:
        antes_camara, antes_senado = len(candidatos_camara), len(candidatos_senado)
        candidatos_camara = [c for c in candidatos_camara if c["menciona_aviacao"]]
        candidatos_senado = [c for c in candidatos_senado if c["menciona_aviacao"]]
        print(
            f"--exigir-aviacao: Câmara {antes_camara}->{len(candidatos_camara)} | "
            f"Senado {antes_senado}->{len(candidatos_senado)}"
        )

    chaves_existentes = carregar_chaves_existentes(str(BASE_XLSX_PATH))
    linhas = montar_linhas(candidatos_camara, candidatos_senado, chaves_existentes)

    slug = _slug(tema_alvo)
    out_path = f"Monitoramento_Piloto_{slug}.xlsx"
    exportar_xlsx(linhas, out_path)
    print(f"Gerado: {out_path} ({len(linhas)} linhas)")
