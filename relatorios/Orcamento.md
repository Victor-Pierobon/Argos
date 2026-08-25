# Orçamento

## Resumo

- **Candidatos brutos**: 738 (Câmara 618 + Senado/Congresso 120, após `--exigir-anac`)
- **Aprovados**: 18
- **Reprovados**: 720
- **Flag usada**: `--exigir-anac` (decidida previamente em `config/keywords.json`)
- Piloto com 738 linhas, abaixo do teto de 1000 — não houve `LOOP_STOP`.

## Observações e decisões não óbvias

1. **Achado estrutural nas keywords deste tema**: a lista em `config/keywords.json` inclui `"ANAC"` como
   uma keyword própria, em OR com os termos orçamentários (`orçamento`, `LOA`, `PPA`, `dotação
   orçamentária`, `contingenciamento`, `corte de orçamento`). O radar original do SIGALEI
   (`radares_sigalei_reescritos.md`, linha 239) é, na verdade, uma consulta **AND**: `(ANAC) + (orçamento |
   LOA | PPA | dotação orçamentária | contingenciamento | corte de orçamento) + (ANAC | aviação civil |
   aéreo)` — ou seja, exige menção a ANAC **e** a um termo orçamentário juntos. Como o motor de match do
   `main.py` é OR simples por keyword, incluir `"ANAC"` na lista faz qualquer proposição que apenas cite
   a ANAC (por qualquer motivo, sem relação com orçamento) entrar como candidata — e a flag
   `--exigir-anac` não corrige isso, pois já é redundante com essa keyword. Resultado: 674/738 candidatos
   (91%) bateram **somente** na keyword `anac`, sem nenhum termo orçamentário. Não alterei a config
   (fora de escopo desta sessão — keywords já vêm decididas), mas tratei isso na curadoria: descartei em
   bloco os candidatos que bateram só em `anac` e não têm conteúdo orçamentário real (ver grupo 4 abaixo).
   Amostra de 20 ementas aleatórias + busca por vocabulário orçamentário adjacente (recursos, verba,
   receita, repasse, investimento, despesa etc.) nas 674 confirmou zero falsos-negativos relevantes fora
   dos casos já tratados nos grupos 2 e 3.
2. **Fundos setoriais não são "orçamento da ANAC"**: mecanismos de receita/fundo específicos do setor
   aéreo (FNAC, Fundo Aeroviário, ATAERO/Adicional de Tarifa Aeroportuária, contribuições sociais do
   transporte aéreo/portuário) foram reprovados — não são a dotação orçamentária/LOA/PPA/contingenciamento
   da autarquia ANAC, e sim receitas extra-orçamentárias de terceiros (Ministério, INFRAERO) geridas fora
   do orçamento da agência.
3. **Requerimentos de auditoria orçamentária multi-agências que citam a ANAC nominalmente** (`SF|REQ
   63/2025`, `SF|REQ 40/2025`) foram aprovados mesmo tratando de 7 agências reguladoras de uma vez —
   citam "Agência Nacional de Aviação Civil (ANAC)" explicitamente na lista de órgãos a auditar
   (dispositivo operativo real, ainda que embutido em requerimento mais amplo).
4. **`CD|RIC 3737/2025`** (suspensão de provas teóricas pela ANAC) foi o caso mais ambíguo: a ementa não
   afirma explicitamente relação com corte orçamentário, mas a keyword `contingenciamento` bateu no texto
   completo do requerimento. Na dúvida real, decidi pela opção que preserva recall (aprovar) — decisão
   conservadora conforme critério de prioridade de recall completo.
5. **Lei Geral das Agências Reguladoras (13.848/2019) e antecessoras** (`CD|PL 2910/2015`, `CD|PL
   6621/2016`, `CN|VET 23/2019`, `SF|PLS 495/2015`): tratam de gestão/autonomia/orçamento das agências
   reguladoras federais, alterando entre outras a Lei 11.182/2005 (lei de criação da ANAC) — aprovadas por
   conterem dispositivo operativo real sobre autonomia orçamentária/financeira da ANAC, embutido em lei
   mais ampla que cobre várias agências.
6. **`SF|REQ 5/2020`** (audiência pública sobre financiamento da aviação civil regional, cita o "plano de
   metas da ANAC") foi reprovado — trata de financiamento/planejamento de expansão de infraestrutura
   aeroportuária regional entre vários ministérios, não de dotação/LOA/PPA/contingenciamento da ANAC em
   si; mais afim a outro tema (ex. "Plano de trabalho do MPOR").

## Aprovados (18)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD\|RIC 1354/2025 | Limitações orçamentárias e de pessoal enfrentadas pela ANAC. |
| CD\|RIC 3603/2024 | Cancelamento de R$ 213 milhões do orçamento de sete agências reguladoras de infraestrutura, incluindo a ANAC. |
| CD\|RIC 3737/2025 | Suspensão de provas teóricas pela ANAC — ver observação 4 (aprovado por cautela de recall). |
| CD\|RIC 3943/2025 | Contingenciamento orçamentário de R$ 30 milhões (Decreto 12.477/2025) que afetou as atividades da ANAC. |
| CD\|RIC 4153/2025 | Redução orçamentária e do quadro de servidores nas agências reguladoras federais nos últimos 10 anos (inclui ANAC). |
| CD\|RIC 1654/2026 | Impactos do contingenciamento orçamentário sobre as atividades da ANAC. |
| CD\|RIC 1659/2026 | Redução de ~40% das ações de fiscalização do setor aéreo após bloqueios orçamentários. |
| CD\|RIC 1685/2026 | Impactos do bloqueio orçamentário imposto à ANAC. |
| CD\|RIC 1686/2026 | Critérios que fundamentaram o bloqueio orçamentário incidente sobre a ANAC. |
| CD\|RIC 2081/2026 | Bloqueios, contingenciamentos e riscos à capacidade fiscalizatória das agências reguladoras federais em 2026 (inclui ANAC). |
| CD\|PL 2910/2015 | Gestão/organização/controle social das agências reguladoras (altera a lei de criação da ANAC) — ver observação 5. |
| CD\|PL 6621/2016 | Mesma matéria de PL 2910/2015, versão posterior — ver observação 5. |
| CN\|VET 23/2019 | Veto parcial à lei de PL 6621/2016 (Lei Geral das Agências Reguladoras) — ver observação 5. |
| SF\|PLS 495/2015 | Amplia autonomia/capacidade técnica/poderes de regulação das agências reguladoras, incluindo a lei da ANAC — ver observação 5. |
| SF\|REQ 55/2025 | Situação orçamentária das agências reguladoras federais e reflexos na capacidade regulatória do Estado. |
| SF\|REQ 63/2025 | Auditoria contábil/financeira/orçamentária de 7 agências reguladoras, citando a ANAC nominalmente — ver observação 3. |
| SF\|REQ 40/2025 | Solicitação ao TCU de auditoria orçamentária das mesmas 7 agências, citando a ANAC nominalmente — ver observação 3. |
| SF\|REQ 58/2026 | Impactos do bloqueio orçamentário (Decreto 12.990/2026) sobre agências reguladoras de infraestrutura. |

## Reprovados (720)

Não listados individualmente (volume grande, dominado por um padrão único de ruído — ver observação 1);
todos marcados em `Monitoramento_Piloto_Orcamento.xlsx` (`Sinalizado para exclusão (curadoria)?` = SIM)
com o motivo do grupo. Quatro padrões:

1. **660 itens** — bateram somente na keyword `anac` (sem nenhum termo orçamentário do radar): tratam de
   assuntos regulatórios, operacionais ou institucionais da aviação civil em geral, sem relação com
   orçamento (ver observação 1).
2. **8 itens** — fundo/receita setorial distinto do orçamento da ANAC (ver observação 2): `CD|PL
   5635/2016`, `CD|MPV 714/2016`, `CD|PLV 13/2016`, `CN|VET 30/2016` (mesma matéria, 3 estágios
   legislativos: extinção do ATAERO), `CD|RIC 296/2020` (Fundo Aeroviário), `SF|PL 484/2020`, `CD|PL
   3057/2022` (FNAC), `CD|PL 79/2020` (contribuições sociais do setor aéreo/portuário).
3. **7 itens** — investimento/financiamento setorial de infraestrutura ou passageiro, não dotação/LOA/PPA/
   contingenciamento da ANAC: `CD|RIC 3487/2025`, `CD|RIC 7643/2025`, `CD|PL 5837/2025`, `CD|PL
   6483/2025` (Milhas Públicas), `CD|PL 5748/2023` (compensação a passageiro), `SF|REQ 20/2026` (crise
   financeira das companhias aéreas), `SF|REQ 5/2020` (ver observação 6).
4. **45 itens** — menção a termo orçamentário (orçamento/LOA/PPA/dotação/contingenciamento) em ato ou lei
   genérica do governo federal (reforma tributária IBS/CBS, LOA anual da União, relatórios bimestrais de
   receitas/despesas primárias ao Congresso, reorganização ministerial, criação de outra agência/carreira,
   acordo internacional, malha rodoviária, VANTs, previdência complementar etc.), sem dispositivo
   operativo específico sobre o orçamento da ANAC — menção a "ANAC" incidental.
