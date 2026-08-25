# Passagem Aérea

**Piloto:** 896 candidatos (Câmara 597 + Senado 299, após `--exigir-aviacao`) → **275 aprovados** mesclados na Definitiva.

## Ajuste de keywords antes da curadoria

A lista original de `config/keywords.json` já vinha revisada, mas o cruzamento com a base
manual confirmada (44 proposições já tageadas "Passagem Aérea" em `Monitoramento_Consolidado.xlsx`)
mostrou 6 delas ausentes do piloto por variação de linguagem não coberta:
"não se apresentar para o voo/embarque" e "não tenha embarcado no voo" (conceito de no-show em
português, sem usar o termo em inglês) e "transferência **do** bilhete" (preposição "do" em vez de
"de"). Adicionadas 6 variantes a `keywords.json` e o pipeline foi rodado 3x até recuperar 5 das 6
(`PL 1885/2024`, `PL 1886/2023`, `PL 4645/2025`, `PL 4857/2024`, `PL 1673/2019` já estava). A 6ª
(`PL 4854/2009`, "transferência do bilhete de passagem aérea") não é recuperável: o cache da Câmara
só cobre 2015+.

**Gaps estruturais restantes (13 de 44), não corrigíveis nesta sessão:**
- `INC 501/2024`, `OFC` (×3), `MPOR|PL` (×4), `REQ` da Câmara (×2), `PDL 3833/2026` — tipos fora do
  escopo do pipeline (só busca `{PL,PLP,PEC,MPV,PDL,PDC,PLV,RIC,MSC}` na Câmara + REQ do Senado; ver
  HANDOFF §5).
- `PL 3833/2026` — ementa vazia na própria base Consolidado (problema de dado, não de keyword).
- `PL 4854/2009` — anterior a 2015, fora do cache.

## Critério geral de exclusão

Além dos critérios padrão (§3-B item 4), a maior fonte de sinal nesta curadoria foi comparar cada
candidato contra os temas **já existentes** em `Monitoramento_Consolidado.xlsx` (Bagagem, Marcação de
assento, Programa de Fidelidade/Milhagem, Gratuidade, Acessibilidade, Cabotagem, Resolução 400,
Serviços aéreos, Direitos do Passageiro, Acordo Aéreo, entre outros): candidatos já classificados
nesses temas na base, ou temáticamente idênticos a eles, foram reprovados para não invadir escopo
alheio — mesmo quando genuinamente sobre aviação. Essa checagem sozinha respondeu por ~65 exclusões.

## Padrões de reprovação (620 no total)

**Requerimento de licença/missão oficial de parlamentar (180).** REQ do Senado padrão ("Requer
licença para desempenhar missão oficial...", "Autorização para desempenho de missão parlamentar...")
que só menciona "passagens aéreas" no trecho padrão de custeio da viagem — não é sobre o tema. Bloco
homogêneo, validado por amostragem.

**Fiscalização de gastos/comitiva de autoridades (90).** RIC pedindo informação sobre gastos com
passagens/diárias de ministros, presidente, primeira-dama, comitivas oficiais — transparência de
despesa pública, não é sobre o mercado/produto passagem aérea (distinto do padrão que a base já
confirma, que é sobre preço/tarifa/cartel/SENACON — ver "Aprovações não óbvias" abaixo).

**Keyword genérica "reembolso" isolada (84).** Candidatos que só bateram em "reembolso" (sem nenhuma
outra keyword de aviação) eram, com uma única exceção, leis completamente alheias (Código Civil,
seguro privado, acordos internacionais/MSC de orçamento, Seguro DPVAT) que mencionam "reembolso" em
contexto não aeronáutico — o `--exigir-aviacao` só garante menção a aviação em algum lugar do texto
integral, não relação real com o tema.

**Ementa sem nenhum termo de aviação (46).** Candidatos PL/MPV/MSC/etc. cuja única keyword batida foi
"passagem aérea"/"passagens aéreas" (bare) e cuja ementa não menciona nada de aviação — sinal de
colisão pontual da frase em algum ponto do texto integral (leis sobre energia, eleições, orçamento,
etc.), não dispositivo real sobre o tema.

**Veto/decreto legislativo (25).** Todos os VET/PDC/PDS batidos por keyword eram sobre matéria
totalmente alheia (LDO, reforma eleitoral, decretos de outros ministérios) ou — os PDC de 2016-2018 —
sustação de dispositivos da Resolução 400/ANAC, que já tem tema próprio ("Resolução 400") na base.

**Já classificada em outro tema (66, distribuído em ~35 temas diferentes).** Detalhe no critério
geral acima; os maiores blocos foram Resolução 400 (16), Gratuidade (12), Bagagem (11), Serviços
aéreos (9), Acessibilidade (9), Programa de Fidelidade/Milhagem (7).

**Casos individuais (82) — sem padrão comum, um motivo por grupo temático:**
- *Tópico correlato mas de outro escopo (candidato novo, ainda não tageado em nenhum tema, mas
  claramente do mesmo campo semântico de um tema irmão já existente):* `PL 2225/2019` (fidelidade),
  `PL 4393/2023`, `PL 5231/2025`, `PL 5255/2025` (bagagem), `PL 8482/2017` (intérprete Libras —
  acessibilidade), `PL 1963/2019` ("passagem de fauna", homônimo — nada a ver com bilhete aéreo),
  `PL 4320/2023` (cabotagem emergencial), `MSC 576/2016`, `MSC 580/2016` (acordos de serviços aéreos
  bilaterais — tema Acordo Aéreo), `PLP 409/2017` (taxa de passaporte, não passagem).
- *Desconto/tarifa social para grupo específico (luto, tratamento de saúde, idoso) — mesmo padrão do
  tema "Gratuidade" já confirmado na base (ex. `PL 5468/2025`), mesmo sem estar tageado ainda:*
  `PL 243/2019`, `PL 1373/2019`, `PL 2807/2019`, `PL 8308/2017`, `PL 9453/2017`, `SF PL 5190/2019`,
  `SF PL 4188/2023`, `PL 1411/2026`, `PL 3646/2026` (estatuto idoso, menção incidental).
- *Modal de transporte errado — keyword bateu mas o dispositivo é sobre ônibus/trem/navio, não avião:*
  `PL 169/2022` (cruzeiros marítimos), `PL 569/2026` (rodoviário/ferroviário/marítimo, exclui
  expressamente o aéreo).
- *Segurança/saúde a bordo, não bilhete/tarifa:* `PL 1500/2015` (info de saúde em voo), `SF PL
  361/2023` (crimes a bordo), `PL 3989/2026` (responsabilidade médica em emergência a bordo), `PL
  5497/2023` (aviso de trombose no bilhete — o bilhete é só o suporte da mensagem).
- *Incentivo fiscal/turismo, não regulação do bilhete:* `PL 3835/2020`, `PL 572/2025` (dedução IRPF
  de despesa de viagem), `PLP 546/2018` (direitos do contribuinte).
- *Transparência/LAI genérica, sem ligação real com o tema:* `PL 2857/2022`, `PL 6113/2019`, `PL
  3359/2023`, `PL 4309/2024`, `PL 1857/2023`.
- *Fiscalização de gastos com fraseado que escapou do filtro genérico:* `RIC 1002/2026`, `RIC
  1258/2024`, `RIC 1455/2026`, `RIC 1600/2016`, `RIC 1601/2016`, `RIC 1603/2016`, `RIC 235/2021`,
  `RIC 285/2025`, `RIC 286/2025`, `RIC 3339/2024`, `RIC 3406/2024`, `RIC 349/2026`, `RIC 3832/2025`,
  `RIC 497/2020`, `RIC 5253/2025`, `RIC 56/2025`, `RIC 6013/2025`, `RIC 6480/2025`, `RIC 6530/2025`,
  `RIC 732/2026`, `RIC 799/2026`.
- *RIC/REQ sobre setor aéreo em geral, não sobre bilhete/tarifa especificamente (audiência pública
  multitemática, aeroporto específico, operação de empresa, combustível):* `RIC 96/2019`
  (recuperação judicial Avianca), `RIC 566/2023` (aeroportos RJ), `RIC 2610/2023`
  (atrasos/cancelamentos), `RIC 3492/2018` (ferrovia, nada a ver), `RIC 979/2026` (querosene/
  cancelamento em massa), `RIC 3933/2025` (ANP, nada a ver), `RIC 3501/2018`, `RIC 3569/2018`
  (livro/cultura, nada a ver), `REQ 65/2023`, `REQ 142/2023` (audiência ampla sobre todo o setor),
  `REQ 20/2023` (turismo/reforma tributária), `REQ 3/2024` (cabotagem/mercado), `REQ 9/2021`
  (mercado geral pós-pandemia, sem menção a preço/tarifa), `REQ 4/2022` (convite a secretário, sem
  relação), `REQ 92/2023` (inclusão administrativa em outro requerimento), `PDL 614/2026`
  (adidância tributária/aduaneira, nada a ver), `PLP 204/2024` (transporte de corpos pela
  Aeronáutica).
- *Sem qualquer sinal de aviação na ementa nem no tópico:* `PL 16/2020`, `PL 1080/2020`, `PL
  2259/2015`, `PL 2433/2024`, `PL 3328/2020`, `PL 3450/2024`, `PL 3892/2023`, `PL 4279/2016`,
  `PL 6055/2023`, `PL 4643/2026` (conectividade aérea regional — mais próximo do tema futuro
  "Aviação Regional" citado em HANDOFF §8 do que de tarifa/bilhete), `PL 908/2021` (intermediação
  de agências de turismo em geral).

## Aprovações não óbvias (decisão registrada)

- **RIC/REQ sobre preço/tarifa/concorrência de passagens aéreas** foram aprovados mesmo quando o
  formato é "requerimento de informação a ministro" (mesmo padrão da base já confirmada, ex. `RIC
  2237/2024`, `REQ 46/2024`): `RIC 3187/2017`, `RIC 3292/2017`, `RIC 3751/2018`, `RIC 514/2019`,
  `RIC 960/2019`, `RIC 1045/2019`, `RIC 127/2020`, `RIC 343/2020`, `RIC 153/2022`, `RIC 499/2023`,
  `RIC 2678/2023`, `RIC 2864/2023`, `RIC 3013/2023`, `RIC 1092/2023`, `RIC 1438/2024` (caso "123
  Milhas"), `RIC 6528/2025`, `RIC 796/2026`, `RIC 1088/2026`, `RIC 1952/2026`, `SF REQ 43/2019`,
  `SF REQ 32/2022`, `SF REQ 22/2019`, `SF REQ 59/2019`, `RIC 724/2019`, `SF REQ 14/2020` (audiência
  sobre remarcação/reembolso de cia aérea, entidade organizadora).
- **Aquisição de passagens pela administração pública** (`PL 6491/2019`, `PDL 7/2022`, `SF PL
  1313/2022`, `MPV 822/2018`, `MPV 877/2019`, `PLV 16/2019`) — regula como o bilhete é comprado
  (ainda que pelo Estado), dispositivo real sobre o tema.
- **`PLV 9/2021`** (prorroga prazo das medidas emergenciais da Lei 14.034/2020, a "lei do
  reembolso/remarcação" da pandemia) aprovado por ligação direta ao regime de remarcação/reembolso já
  coberto pelo tema, mesmo sem repetir as keywords no corpo do texto.
- **`PL 4927/2019`** (altera art. 231 do Código Brasileiro de Aeronáutica) e **`PL 5347/2019`**
  (inclui art. 229-A) aprovados por precedente direto: `PL 1673/2019`, que insere o mesmo art. 229-A,
  já está confirmado na base para este tema.
- **`PL 494/2021`** (veda precificação dinâmica no CDC, texto genérico sem citar aviação na ementa)
  aprovado com recall conservador — é o tipo de dispositivo tipicamente motivado por reclamação sobre
  tarifa dinâmica de companhia aérea; ambiguidade real, decisão a favor do recall.
- **`SF PL 4813/2020`** (PERBE, financiamento de passagens aéreas de repatriação de brasileiros no
  exterior durante a pandemia) — único aprovado dentro do bloco "reembolso isolado"; financia
  diretamente a aquisição de passagens, ambiguidade real resolvida a favor do recall.
