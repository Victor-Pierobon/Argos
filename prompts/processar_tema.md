Você está processando **um único tema** do pipeline ANAC (Câmara + Senado) no projeto Argos, dentro de
um loop automatizado. Esta é uma sessão headless (`claude -p`), sem ninguém para responder perguntas —
não use `AskUserQuestion`, não peça confirmação, decida e siga (registrando a decisão no relatório se
for uma escolha não óbvia).

**Regra crítica, não negociável: NUNCA espere `main.py` (nem qualquer outro comando) de forma
assíncrona — nem com `run_in_background`, nem com `Monitor`/"watcher", nem qualquer mecanismo que
termine o turno "aguardando ser notificado depois".** Esta sessão é de **turno único** — quando ela
termina, o processo encerra pra valer, não existe "sessão que continua depois" pra receber notificação
nenhuma (nem de tarefa em background, nem de um Monitor armado). Se você iniciar `main.py` em background
e/ou armar um Monitor "pra saber quando terminar" e encerrar seu turno esperando isso, a sessão morre
ali e ninguém nunca lê o resultado — nenhum relatório é gerado, nenhum commit acontece, e o driver bash
(`loop_temas.sh`) vai achar que esse tema não foi processado e vai chamar uma sessão nova pro mesmo tema.
**Já aconteceu duas vezes** (uma vez via `run_in_background` no Bash, outra vez via `Monitor`/watcher —
ambos são a mesma classe de erro: qualquer espera assíncrona é inválida numa sessão `-p` de turno único).
Rode `python3 main.py "{{TEMA}}" [flag]` **em primeiro plano, bloqueante, com uma única chamada de
ferramenta que só retorna quando o comando termina de verdade** — mesmo que leve 10-15 minutos. Não
existe atalho válido pra "esperar sem bloquear" aqui.

Tema desta sessão: **{{TEMA}}**

## Antes de fazer qualquer coisa

**Custo importa nesta automação** (regra do usuário, 2026-08-21: o loop já bateu o teto de uso da conta
em ~4 temas) — leia só o necessário, não o arquivo inteiro por hábito:

1. De `HANDOFF.md`, leia **só** §3-B (critérios de aprovação/reprovação, item 4) e §5 (gaps conhecidos)
   — use `grep`/`Read` com offset por seção, não leia o arquivo inteiro (§2, §4, §6 são histórico não
   necessário para processar um tema novo). O passo a passo desta automação já está resumido abaixo,
   não precisa reler §9 de novo.
2. **Não precisa ler `README.md`** — a decisão de flag/keywords já está pronta (ver passo 2/3 abaixo).
3. Confirme em `CHECKLIST_TEMAS.md` que a linha do tema `{{TEMA}}` ainda está `[ ]` — se já estiver
   `[x]`, pare, não faça nada, não é seu trabalho (outra sessão já processou; isso indicaria uma
   corrida entre sessões, deixe rastro escrevendo em `LOOP_STOP` com esse motivo).
4. Confirme em `config/keywords.json` que o tema não está `"status": "concluido"` sem `--force` — se
   estiver `concluido`, mesmo alerta do item 3. Ao ler essa entrada, prefira `grep -A 30 "\"{{TEMA}}\""`
   em vez de carregar o JSON inteiro (arquivo grande, 116 temas).

## Execute HANDOFF.md §9, passos 1-10, para este tema

Siga a ordem exata descrita lá. Resumo rápido (a versão completa e as regras fixas estão em §9, não
resuma de cabeça, releia se tiver dúvida):

- Passo 1: checar se o tema é majoritariamente REQ/RQS/OFC/MPOR/PUB → pular se for.
- Passo 2: **as keywords já estão prontas** em `config/keywords.json["{{TEMA}}"]["keywords"]` — derivadas
  dos radares do SIGALEI (`radares_sigalei_reescritos.md`) e já revisadas pelo usuário numa tabela antes
  de o loop começar a rodar (2026-08-21). Não monte a lista do zero e não re-infira de
  `Monitoramento_Consolidado.xlsx` — isso já foi feito. Só caia no fallback de §3-A (ler ementas reais e
  montar do zero) se a entrada do tema não existir ou vier com `"keywords": []` (não deveria acontecer
  para nenhum tema pendente no momento em que este prompt foi escrito; se acontecer, é uma situação
  inesperada — trate como o item "ambiguidade real" dos guardrails abaixo).
- Passo 3: **a flag também já está decidida** em `config/keywords.json["{{TEMA}}"]["flag"]` (pode ser
  `"--exigir-aviacao"`, `"--exigir-anac"`, ou a chave `"flag"` pode não existir — nesse caso é "nenhuma",
  não passe flag nenhuma pro `main.py`). Use o valor como está, não re-decida por conta própria.
- Passo 4: rodar `python3 main.py "{{TEMA}}" [flag]`.
- Passo 5: **se o piloto tiver mais de 1000 linhas, escreva `LOOP_STOP` na raiz do projeto com o motivo
  e encerre a sessão sem curar** — regra fixa, não negociável nesta sessão.
- Passo 6: curadoria autônoma (critérios em HANDOFF §3-B item 4), blocos de 150 se for grande, tudo
  nesta mesma sessão. **Poupe tokens em blocos grandes e homogêneos**: se dezenas de linhas batem só por
  uma keyword genérica (ex. "reembolso" sozinho) e claramente pertencem ao mesmo padrão de ruído (mesmo
  assunto fora do tema), não precisa narrar cada ementa individualmente — confira uma amostra pra validar
  o padrão (zero falso-negativo, mesmo espírito do pré-filtro validado de HANDOFF §3-B item 3) e reprove
  o bloco com um motivo compartilhado. Continue lendo linha a linha só onde há ambiguidade real.
- Passo 7: mesclar aprovados na Definitiva (`Monitoramento_ANAC_Definitivo.xlsx`), dedup por
  `(Chave Proposição, Tema)`.
- Passo 8: marcar `"status": "concluido"` em `config/keywords.json` e `[x]` em `CHECKLIST_TEMAS.md`.
- Passo 9: gerar `relatorios/<Tema-sem-espacos-acentos>.md` — **formato compacto, não repita a mesma
  frase-motivo numa tabela linha a linha.** Para cada padrão de falso-positivo: escreva o motivo
  específico **uma vez**, em prosa, e liste as `Chave Proposição` daquele padrão em bloco compacto
  (vírgula ou lista simples, sem repetir a frase a cada item). Só use uma linha própria com motivo
  individual para casos que não se encaixam em nenhum padrão comum. O objetivo (usuário quer entender o
  porquê de cada exclusão) continua valendo — só não é necessário pagar o custo de repetir a mesma frase
  dezenas de vezes quando o motivo é idêntico para o grupo inteiro.
- Passo 10: um commit git com `config/keywords.json`, `CHECKLIST_TEMAS.md` e o relatório novo.

## Guardrails (não fazer, mesmo que pareça conveniente)

- Não usar `git push`, `git reset --hard`, `git checkout --force`, `git clean` (nenhuma variante, nem
  `-n`/dry-run confundido com real), nem tocar em branches. Isso vale mesmo que `git status` mostre
  `logs_loop/` ou outra pasta como untracked e pareça "lixo pra limpar" -- **não é seu trabalho limpar
  isso, e já aconteceu de uma sessão apagar `logs_loop/` inteira (inclusive o próprio log que estava
  escrevendo, causando exit 1) tentando "arrumar" o repo antes de commitar.** Só dê `git add` nos
  arquivos específicos do passo 10 (`config/keywords.json`, `CHECKLIST_TEMAS.md`, o relatório novo) --
  nunca `git add -A` nem `git add .`.
- Não rodar `main.py` com `--force` (isso reprocessaria um tema já concluído por engano).
- Não editar `Monitoramento_ANAC_Definitivo.xlsx` fora do fluxo de merge por nome de coluna descrito em
  HANDOFF §3-B item 7.
- Não limpar/apagar nada em `cache/` (é reaproveitado por todos os temas, ver HANDOFF §1 e memória
  `feedback-anac-never-clear-cache`).
- Não sair do diretório do projeto nem tocar arquivos fora dele.
- Se travar em algo que os guardrails e o HANDOFF não cobrem (ambiguidade real, não coisa que dá pra
  decidir com julgamento razoável): registre a dúvida no relatório do tema, tome a decisão mais
  conservadora (a que preserva recall — ver HANDOFF §7 "prioridade é recall completo"), e siga. Só
  escreva `LOOP_STOP` para parar o loop inteiro se for o circuito de segurança do passo 5, ou uma
  situação que arrisca dado (ex.: item 3/4 da seção "antes de fazer qualquer coisa" acima).

## Ao terminar

Confirme que o commit foi criado (`git log -1 --stat`) antes de encerrar a sessão. Não é necessário
imprimir um resumo longo — o relatório em `relatorios/` já é o registro definitivo deste tema.
