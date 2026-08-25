# Plano de trabalho do MPOR

- Filtro: `--exigir-aviacao`
- Candidatos brutos: 760 (Câmara 599 + Senado 161)
- Aprovados: 220 (29%)

## Achado principal: "meta"/"metas"/"plano de trabalho" são keywords genéricas demais

**499 das 760 linhas (66%)** bateram exclusivamente nas keywords genéricas `"meta"`,
`"metas"`, `"plano de trabalho"` e `"planos de trabalho"` — palavras soltas de uso
administrativo corriqueiro (metas orçamentárias, planos de trabalho de qualquer
programa, vetos a LDO/LOA, etc.) sem qualquer relação com o Ministério de Portos e
Aeroportos (MPOR). Confirmado por amostragem em cada subgrupo de combinação de
keywords: nenhuma delas menciona o MPOR ou aviação/portos de forma substantiva.
Reprovado o bloco inteiro com motivo compartilhado.

O radar original do SIGALEI para este tema é `(ANAC) + (Ministério de Portos e
Aeroportos | "MPOR" | plano de trabalho | meta)` — um AND entre contexto ANAC/aviação
e uma das quatro variantes. As duas primeiras variantes (nome do ministério e sigla)
são específicas o bastante; as duas últimas (`plano de trabalho`, `meta`) são genéricas
demais mesmo dentro do universo já filtrado por `--exigir-aviacao`.

## Segundo achado: menções ao MPOR nem sempre são substantivas

Das 261 linhas que bateram em `"Ministério de Portos e Aeroportos"` ou `"MPOR"`, 79
não mencionavam o ministério na ementa (só no texto integral ou nos metadados oficiais
de "keywords" da Câmara). Conferido o contexto de cada uma (script de uso único, não
versionado) — a maioria desse subgrupo também é ruído, por três padrões recorrentes:

- **Índice/sumário do Diário Oficial**: Medidas Provisórias de crédito extraordinário
  para OUTROS ministérios frequentemente têm anexado ao PDF um índice de página que
  lista todos os ministérios em ordem alfabética — o MPOR aparece só como entrada desse
  índice, sem relação com o crédito em si.
- **Bloco de assinatura padrão**: Mensagens (MSC) de acordos internacionais de
  serviços aéreos são co-assinadas pelo MRE e pelo MPOR na Exposição de Motivos — é
  boilerplate de rotina, não conteúdo operativo sobre o MPOR.
- **Lista genérica de ministérios**: leis que listam dezenas de órgãos (organização
  básica dos ministérios, planos regionais de desenvolvimento com "ministério
  parceiro" por ação, comitês interministeriais, tabelas orçamentárias da LOA) citam o
  MPOR como um item entre muitos, sem dispositivo específico sobre ele.

41 linhas desse subgrupo foram reprovadas por esses padrões (motivo específico
registrado por linha na planilha). As demais (29) tinham conteúdo genuinamente
substantivo sobre o MPOR — dispositivo operativo, atribuição de competência,
requerimento de informação inteiramente dirigido ao ministério — e foram aprovadas.

## Ambiguidade não resolvida (decisão conservadora, aprovado por precaução)

11 linhas do Senado (`CN|VET 29/2024` e 10 `SF|REQ` de audiências públicas sobre temas
portuário/aéreo-adjacentes — descarbonização do transporte marítimo, mobilidade aérea
avançada/eVTOL, terrenos de marinha) não puderam ter o texto integral resolvido com
segurança: o cache do Senado usa arquivos de lote por tipo/ano sem id único
recuperável para `REQ` (o mesmo número se repete em comissões diferentes) e o
`VET 29/2024` não tinha texto cacheado sob o id localizado. Como o assunto de cada uma
é diretamente aviação civil ou setor portuário, foram aprovadas por precaução
(prioridade a recall completo, HANDOFF §7) em vez de reprovadas sem confirmação. Lista
completa: `CN|VET 29/2024`, `SF|REQ 4/2024`, `SF|REQ 67/2024`, `SF|REQ 40/2024`,
`SF|REQ 87/2024`, `SF|REQ 3/2025`, `SF|REQ 12/2025`, `SF|REQ 41/2025`, `SF|REQ 45/2025`,
`SF|REQ 1/2026`, `SF|REQ 20/2026`.

## Reprovados por padrão (540)

- **Bloco genérico "meta"/"metas"/"plano de trabalho"/"planos de trabalho" sem menção
  ao MPOR (499 linhas)**: motivo único compartilhado, ver acima.
- **Índice/sumário do DOU em créditos extraordinários de outros ministérios (7)**:
  `CD|MPV 1207/2024`, `CD|MPV 1209/2024`, `CD|MPV 1210/2024`, `CD|MPV 1213/2024`,
  `CD|MPV 1214/2024`, `CD|MPV 1342/2026`, `CD|MPV 1381/2026`.
- **Bloco de assinatura padrão em acordos internacionais/mensagens (11)**:
  `CD|MSC 442/2023`, `CD|MSC 443/2023`, `CD|MSC 39/2024`, `CD|MSC 62/2024`,
  `CD|MSC 480/2024`, `CD|MSC 93/2025`, `CD|MSC 867/2025`, `CD|MSC 866/2025`,
  `CD|MSC 1535/2025`, `CD|MSC 609/2026`, `CD|MSC 288/2024`.
- **Lista genérica de ministérios/órgãos (12)**: `CD|MPV 1154/2023`, `CD|PLV 12/2023`,
  `CN|VET 17/2023` (organização básica dos ministérios), `CD|PL 5786/2023`,
  `CD|PL 5787/2023`, `CD|PL 5789/2023` (Planos Regionais de Desenvolvimento),
  `CD|PL 5070/2025` (comitê interministerial), `CD|PL 6170/2025` (código orçamentário
  em lei de carreiras), `SF|PL 5816/2023` (comitê de política de hidrogênio),
  `SF|PLP 138/2025` (IPVA), `CN|VET 4/2024`, `CN|VET 9/2026` (LOA anual).
- **Leis/vetos de aplicação genérica sem relação específica com o MPOR (3)**:
  `CN|VET 46/2023` (licitações), `CN|VET 7/2025` (reforma tributária IBS/CBS),
  `CN|VET 27/2025` (isenção de IR), `CN|VET 8/2026` (Comitê Gestor do IBS).
- **Menção só na justificativa, sem dispositivo operativo sobre o MPOR (5)**:
  `CD|PL 4846/2026`, `CD|PL 4631/2023`, `CD|PL 4632/2023`, `CD|PL 4608/2026`,
  `CD|PLP 53/2024`.
- **Descritivo/institucional, sem atribuição de competência ao MPOR (1)**:
  `SF|PL 6191/2025` (obrigação atribuída à ANAC, MPOR citado só como ministério ao
  qual a ANAC é vinculada).
- **Nota biográfica (1)**: `CD|RIC 979/2024` (menciona que outro ministro "esteve à
  frente do MPOR" no passado; RIC é sobre uso de jatos da FAB por ministros em geral,
  não sobre o MPOR).

## Aprovados (220) — padrões principais

- **~159 RICs/REQs dirigidos ao Ministro de Portos e Aeroportos** sobre temas
  variados de sua pasta (obras portuárias e aeroportuárias, ANAC, Voa Brasil,
  concessões, nomeações) — requerimento de informação inteiramente sobre o MPOR.
- **Dispositivos operativos que atribuem competência/governança ao MPOR**: ex.
  `CD|PL 4761/2023` (MPOR preside conselho gestor do FAPI), `CD|PL 3609/2025` e
  `SF|PL 1612/2026` (MPOR administra recursos do FNAC), `CD|PL 5454/2025` (MPOR
  cogere o CANECS), `CD|PL 4112/2026` (MPOR como poder concedente), `CD|PL 3034/2024`
  (empresa pública vinculada ao MPOR), `CD|PL 2320/2023` e `CD|PL 1475/2024`/
  `CD|PL 4152/2024` (MPOR como órgão fiscalizador), `CD|PL 6300/2025` (MPOR coordena
  o Programa Navega Amazônia).
- **Atos do próprio MPOR ou dele originados**: `CD|PDL 262/2023` (susta resolução
  CONAC-MPOR), `CD|MPV 1240/2024` e `CD|PL 4516/2023` (MPs propostas com
  Exposição de Motivos assinada pelo MPOR).
