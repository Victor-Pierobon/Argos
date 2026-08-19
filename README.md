# Argos — Monitoramento de Proposições ANAC (Câmara + Senado)

Pipeline que busca, nas APIs de Dados Abertos da Câmara dos Deputados e do Senado
Federal, proposições legislativas (2015–2026) relacionadas aos temas de interesse da
ANAC, e gera planilhas `.xlsx` para curadoria manual.

Para o histórico de decisões, descobertas técnicas e o estado detalhado de cada tema,
ver `HANDOFF.md` (não versionado no git — arquivo de trabalho local).

## 1. Instalação

Requer Python 3.10+.

```bash
pip install -r requirements.txt
```

## 2. Baixar o universo de proposições (rodar uma vez)

Antes de rodar qualquer tema, é preciso povoar o cache local com todas as
proposições em escopo (Câmara: PL, PLP, PEC, MPV, PDL, PDC, PLV, RIC, MSC; Senado: mesmo
conjunto, objetivo="Iniciadora", + REQ (sempre, sem exigir objetivo — a API do Senado
nunca preenche esse campo pra Requerimento); mais vetos presidenciais (sigla VET),
deliberados em sessão conjunta do Congresso Nacional (casa="CN", não "SF"); anos
2015–2026 — configurável em `config/settings.py`).

```bash
python3 preaquecer_textos.py
```

O que esse script faz:
- Lista todas as proposições do período via os endpoints de lote da Câmara e do
  Senado (cache em `cache/camara/` e `cache/senado/`).
- Baixa e extrai o texto integral (PDF → texto) de cada uma, salvando em
  `cache/textos/`.

Detalhes importantes:
- **Demorado**: universo de ~97.700 proposições, estimativa de 30–80h de execução
  contínua (throttle de rede + parse de PDF). Rede: ~5–15GB de tráfego. Disco final:
  ~850MB em `cache/textos/`.
- **Seguro de interromper e retomar**: cada documento é salvo no cache assim que é
  baixado; rodar o script de novo pula tudo que já está em `cache/`. Pode rodar em
  background e continuar depois, inclusive em outra sessão.
- **Rodar só uma vez**: depois de completo, todo `main.py "<Tema>"` usa exclusivamente
  o cache local — sem chamada de rede nenhuma. Só é preciso rodar de novo se quiser
  atualizar o universo com proposições apresentadas após o último cache (não há
  script de atualização incremental ainda — refazer a rodada completa é seguro pois
  pula o que já está em cache).

Para acompanhar o progresso: o script imprime `[i/total]` a cada 200 itens
processados, com taxa e ETA. Redirecione para um log se rodar em background:

```bash
python3 preaquecer_textos.py > preaquecer.log 2>&1 &
```

## 3. Rodar o pipeline para um tema

```bash
python3 main.py "<Nome do Tema>" [--force] [--exigir-anac] [--exigir-aviacao]
```

- `"<Nome do Tema>"` precisa ser exatamente uma chave existente em
  `config/keywords.json` (ver seção 4 para adicionar um tema novo). Consulte
  `CHECKLIST_TEMAS.md` para a lista dos 125 temas e quais já foram processados.
- Gera `Monitoramento_Piloto_<Tema>.xlsx` (sem espaços/acentos no nome do arquivo) na
  raiz do projeto, com todas as proposições que bateram alguma keyword do tema
  (ementa + ementa detalhada + keywords oficiais + texto integral), mais colunas de
  apoio à curadoria: `Keywords que bateram (debug)`, `Menciona ANAC?`,
  `Menciona contexto de aviação?`, `Já estava no monitoramento?`.
- Com o cache já pré-aquecido (passo 2), roda 100% local — leva uns 10–15min por
  tema (tempo de leitura/regex sobre ~97,7 mil textos, não é gargalo de rede).

### Flags

| Flag | Quando usar |
|---|---|
| (nenhuma) | Padrão. Bom para temas com keywords intrinsecamente aeronáuticas (ex. "Acidentes Aéreos", "Abertura/Expansão de Mercado") — as próprias keywords já garantem relevância, filtro extra só perderia recall. |
| `--exigir-aviacao` | **Recomendado para temas amplos/genéricos** cujas keywords também aparecem fora do contexto de aviação (ex. "Acessibilidade", "Direitos do Consumidor"). Exige que o texto também contenha algum termo de aviação (`TERMOS_AVIACAO` em `config/settings.py`) — mais permissivo que `--exigir-anac`, captura casos que falam de aeroporto/avião sem citar a agência pelo nome. Filtra **antes** do enriquecimento (autor, partido, situação, relator), o que evita rodadas de quase 1h em temas com muitos candidatos brutos. |
| `--exigir-anac` | Mais estrito: exige a citação literal de "ANAC" ou "Agência Nacional de Aviação Civil". Só use se quiser especificamente esse subconjunto (costuma descartar a maioria dos casos reais em temas amplos — ver `HANDOFF.md`). |
| `--force` | Necessário para reprocessar um tema já marcado `"status": "concluido"` em `config/keywords.json` (proteção contra reprocessar/duplicar por engano). |

**Antes de rodar um tema amplo pela primeira vez**, decida se ele precisa de
`--exigir-aviacao` — rodar sem filtro em tema com keywords genéricas pode gerar
milhares de candidatos brutos e travar em enriquecimento por API (aconteceu com
"Acessibilidade" sem filtro: ~35min sem terminar). Na dúvida, comece com
`--exigir-aviacao`.

**Não deixe o arquivo `Monitoramento_Piloto_<Tema>.xlsx` aberto no Excel enquanto o
script roda** — um autosave do Excel pode sobrescrever o resultado novo com a versão
antiga que ele tinha em memória. Feche o arquivo (sem salvar) antes de rodar de novo.

## 4. Adicionar um tema novo

Edite `config/keywords.json` e adicione uma entrada:

```json
"Nome do Tema": {
  "status": "em_andamento",
  "keywords": ["termo 1", "termo 2", "frase específica"]
}
```

Dicas de precisão (ver `HANDOFF.md`, seção 2, para o histórico completo):
- Prefira frases completas a siglas curtas de 3–4 letras — siglas colidem fácil com
  outros sentidos em busca de texto integral (ex.: "FDR" bateu em "Fdr" = abreviação
  de "Federação" no rodapé de assinatura de qualquer deputado de partido federado).
- Evite palavras soltas muito genéricas (ex.: "deficiência" sozinha bate em
  "deficiência de recursos", não só em pessoa com deficiência).
- Depois de rodar, use a coluna `Keywords que bateram (debug)` na planilha de saída
  para identificar qual keyword está causando ruído antes de aceitar o resultado.

## 5. Fluxo de curadoria (do piloto até a planilha definitiva)

1. Rodar `main.py "<Tema>"` (com a flag certa, ver seção 3).
2. Revisar `Monitoramento_Piloto_<Tema>.xlsx` linha a linha — conferir a ementa
   completa (e o texto integral em `cache/textos/{CASA}_{id}.txt` quando a ementa não
   for suficiente), não só a coluna de debug.
3. Remover as linhas de falso-positivo do arquivo piloto.
4. Copiar as linhas aprovadas para `Monitoramento_ANAC_Definitivo.xlsx` (mesmo layout
   de 52 colunas — copiar linha a linha preserva os valores).
5. Marcar `"status": "concluido"` no tema em `config/keywords.json` e `[x]` na linha
   correspondente de `CHECKLIST_TEMAS.md`.

## 6. Trabalhando com outra pessoa

O código (`config/`, `fontes/`, `core/`, `main.py`, `preaquecer_textos.py`,
`CHECKLIST_TEMAS.md`) está no git — clonar o repositório é suficiente para isso. Três
coisas **não** estão no git (ver `.gitignore`) e precisam ser copiadas manualmente
(pen drive, drive compartilhado, etc.) para a segunda pessoa não precisar refazer do
zero:

- **`cache/`** (~850MB) — resultado do pré-aquecimento (seção 2). Copiar evita as
  30-80h de download; sem ele, `preaquecer_textos.py` builda tudo de novo do zero (é
  seguro rodar em paralelo em duas máquinas, cada uma com seu próprio cache, mas é
  trabalho duplicado à toa já que o cache é idêntico para as duas).
- **`Monitoramento_Consolidado.xlsx`** — base histórica usada pelo dedup
  (`core/dedup.py`); sem ela, tudo aparece como "novo" mesmo o que já estava
  monitorado.
- **`Monitoramento_ANAC_Definitivo.xlsx`** — planilha mestra com o que já foi
  curado. Copiar o estado atual antes da outra pessoa começar, senão o trabalho dela
  não tem como saber o que já está aprovado.

**Dividir o trabalho por tema** (evita as duas pessoas mexendo na mesma planilha ao
mesmo tempo): escolher temas `[ ]` diferentes em `CHECKLIST_TEMAS.md`. Como esse
arquivo e `config/keywords.json` estão no git, dá pra usar commit+push pra "reservar"
um tema (marcar `"status": "em_andamento"` e commitar antes de começar a rodar) e
`git pull` pra ver o que a outra pessoa já pegou.

**Mesclar os resultados**: como `Monitoramento_ANAC_Definitivo.xlsx` não está no git
(propositalmente — é dado curado manualmente, não código), as duas pessoas vão acabar
com cópias divergentes do arquivo. Mais simples: uma pessoa fica como dona da cópia
canônica; a outra manda só o `Monitoramento_Piloto_<Tema>.xlsx` já curado (passo 2-3
da seção 5) de volta pra ela copiar as linhas na master, em vez de cada uma mesclando
na própria cópia da Definitiva.

## Estrutura do projeto

```
config/
  settings.py        # anos, tipos por fonte/casa, throttle, listas de termos (ANAC, aviação)
  keywords.json       # dicionário de temas -> {status, keywords}
fontes/
  camara.py            # API Dados Abertos Câmara (listagem em lote, detalhe, autores)
  senado.py            # API Dados Abertos Senado (processos, detalhe, relator)
  texto_integral.py    # download + extração de texto de PDF (pypdf), cache em cache/textos/
  http_cache.py        # cliente HTTP com throttle/retry + cache atômico em disco
core/
  normalize.py         # normalização de texto (lower, remove acento, colapsa espaço)
  match.py              # matching de keywords por tema (word-boundary regex, sem score)
  dedup.py              # deduplicação contra a base já existente
  build_output.py      # monta as colunas da planilha de saída
main.py                 # orquestra a busca para um tema e gera o piloto
preaquecer_textos.py    # popula cache/textos/ para todo o universo (rodar uma vez, seção 2)
cache/                   # cache em disco, não versionado (ver .gitignore)
CHECKLIST_TEMAS.md       # checklist humano dos 125 temas
Monitoramento_ANAC_Definitivo.xlsx   # planilha mestra com as linhas curadas e aprovadas
Monitoramento_Consolidado.xlsx       # base histórica usada para dedup
```
