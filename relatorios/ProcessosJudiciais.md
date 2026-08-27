# Processos Judiciais

## Resumo

- **Candidatos brutos**: 742 (Câmara 622 + Senado/Congresso 120, após `--exigir-anac`)
- **Aprovados**: 3
- **Reprovados**: 739
- **Piloto**: 742 linhas, abaixo do teto de 1000 — não houve `LOOP_STOP`.
- **Keywords do tema** (`ação judicial`, `processo judicial`, `litígio`, `decisão judicial`, `tutela` e
  variantes, mais `ANAC`): a inclusão de `ANAC` como keyword própria do tema, combinada com o filtro
  `--exigir-anac` (que também exige menção a ANAC), fez com que **680 das 742 linhas (92%) batessem
  apenas em `anac`**, sem nenhuma das keywords específicas de processo judicial — ou seja, são
  proposições de aviação civil em geral que mencionam a ANAC, não proposições sobre processos
  judiciais. Aprovação final de 3/742 (0,4%) é resultado direto desse desenho de keywords, não de um
  problema de recall: as 62 linhas restantes (que bateram em pelo menos uma keyword judicial
  específica) foram revisadas uma a uma.

## Observações e decisões não óbvias

1. **Bloco de 680 linhas reprovado em conjunto** (bateu só em `anac`, nenhuma keyword judicial). Validado
   por amostra de 20 linhas ementa completa + varredura adicional das 680 ementas por radicais judiciais
   não cobertos pela lista de keywords (`judicial`, `tribunal`, `stf`, `stj`, `juiz`, `sentença`,
   `acórdão`, `condenaç`, `indeniz`, `recurso judic`, `justiça federal`, `vara`) — 11 ocorrências
   adicionais encontradas e lidas individualmente na íntegra; nenhuma delas tratava de processo judicial
   envolvendo a ANAC/aviação (eram sobre indenização/reembolso ao consumidor, recuperação judicial de
   empresa em bill não relacionado ao tema, auditoria do TCU, deslocamento de ministro do STF) —
   confirma zero falso-negativo nesse bloco. Motivo compartilhado: ementa/texto menciona a ANAC apenas
   incidentalmente (agência consultada, item de lista, órgão citado no cargo do Ministro/destinatário do
   requerimento etc.); nenhum termo específico de processo judicial tem relação real com o objeto da
   proposição.
2. **Padrão "PDC sustando Resolução 400/2016 da ANAC".** Decreto legislativo de sustação de ato
   normativo é ato do Legislativo (art. 49 CF), não processo judicial — mesmo casando a keyword `ação
   judicial`/`decisões judiciais` por proximidade textual. Reprovados: `CD|PDC 576/2016`,
   `CD|PDC 765/2017`, `CD|PDC 891/2018`.
3. **Padrão "acordo internacional/diplomático".** Match espúrio de `ação judicial`/`litígio` no texto de
   tratados de aviação ou comércio, sem processo judicial em pauta. Reprovados: `CD|MSC 458/2016`,
   `CD|MSC 713/2016`, `CD|MSC 520/2021`, `CD|MSC 443/2023`.
4. **Padrão "relatório orçamentário bimestral" (MSC de Avaliação de Receitas e Despesas Primárias)** —
   documento fiscal encaminhado ao Congresso, sem qualquer conteúdo judicial. Reprovados:
   `CD|MSC 201/2019`, `CD|MSC 433/2019`, `CD|MSC 604/2019`.
5. **Padrão "lei genérica sem relação com ANAC/aviação"** (tributário, orçamento, servidor público, sanções
   da ONU, resolução de instituição financeira, regime geral de agências reguladoras, estatuto de
   animais, reforma tributária do IBS/CBS) — usa vocabulário jurídico genérico (`tutela`, `litígio`,
   `decisão judicial`, `ação judicial`) sem qualquer relação com o setor de aviação. Reprovados:
   `CD|PL 2020/2015`, `CD|PL 4252/2015`, `CD|MPV 667/2015`, `CD|PL 6621/2016`, `CD|PL 10431/2018`,
   `CD|PLP 281/2019`, `CD|PLP 67/2021`, `CD|PLP 108/2024`, `CD|PL 1466/2025`, `SF|PL 827/2022`,
   `SF|PL 508/2024`, `SF|PL 6191/2025`, `SF|PLP 138/2025`, `CN|VET 4/2015`, `CN|VET 33/2016`,
   `CN|VET 23/2019`, `CN|VET 15/2020`, `CN|VET 7/2025`, `CN|VET 8/2026` (os últimos vetos correspondem
   aos PLs/PLPs já listados acima).
6. **Padrão "regra de transporte aéreo/direito do consumidor sem processo judicial"** (bagagem, animais
   domésticos/assistência, tarifa, embarque negado, franquia, responsabilidade civil da transportadora,
   treinamento de piloto, interceptação telefônica em aeronaves) — `decisão judicial`/`tutela`/`litígio`
   bate apenas como termo jurídico genérico presente no texto integral (ex. menção ao CDC), sem processo
   judicial real em pauta. Reprovados: `CD|PL 10619/2018`, `CD|PL 1262/2019`, `CD|PL 6273/2019`,
   `CD|PL 332/2020`, `CD|PL 137/2022`, `CD|PL 1339/2022`, `CD|PL 1214/2023`, `CD|PL 2252/2024`,
   `CD|PL 2545/2025`, `CD|PL 3012/2025`, `CD|PL 4152/2024`, `CD|PL 4477/2025`, `CD|PL 5271/2025`,
   `CD|PL 5296/2025`, `CD|PL 6003/2025`, `CD|PL 6327/2025`, `CD|PL 6625/2025`, `CD|PL 6953/2025`,
   `CD|PL 55/2026`, `CD|PL 1718/2026`, `CD|PL 2385/2026`, `SF|PL 1524/2025`.
7. **Padrão "requerimento de informação sobre incidente pontual de companhia aérea"** (embarque negado de
   animal, procedimento em aeroporto) — fiscalização/reclamação administrativa, não processo judicial.
   Reprovados: `CD|RIC 1513/2020`, `CD|RIC 3836/2025`, `CD|RIC 7715/2025`, `CD|RIC 117/2026`.
8. **Casos individuais fora de padrão comum**: `CD|MPV 1317/2025` e `CD|PLV 13/2025` (proteção de dados/ANPD,
   sem relação com aviação); `CD|PL 3603/2025` (objeto real é execução de decisão judicial de dívida
   alimentícia via órgãos administrativos em geral — ANAC citada apenas incidentalmente como um dos
   órgãos administrativos afetados); `SF|PLS 508/2015` (malha rodoviária, sem relação com aviação/ANAC);
   `CD|PL 4125/2026` (monitoramento remoto para segurança pública/ambiental, sem relação com
   aviação/ANAC).
9. **Sem casos de ambiguidade real** que exigissem decisão pelo lado do recall — todas as 62 linhas com
   keyword judicial específica tinham ementa (ou ementa + texto integral, nos 3 casos ambíguos checados
   com mais cuidado) suficientemente clara para decidir com segurança.

## Aprovados (3)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|RIC 96/2019 | Requerimento de informação inteiramente sobre um processo judicial real no setor (recuperação judicial da Avianca e seus reflexos no setor aéreo). |
| SF|PL 2259/2019 | Regula diretamente a judicialização de pedidos de indenização por atraso de voo (indenização automática "sem que precisem entrar na Justiça") — objeto central é processo judicial no setor aéreo. |
| SF|REQ 30/2026 | Audiência pública inteiramente sobre litígios/acordos judiciais de agências reguladoras (incl. ANAC) em concessões e contratos de infraestrutura. |

## Reprovados (739)

- **680** reprovados em bloco por bater apenas na keyword `anac`, sem nenhuma keyword judicial específica
  (ver observação 1) — marcados em `Monitoramento_Piloto_ProcessosJudiciais.xlsx`
  (`Sinalizado para exclusão (curadoria)?` = SIM, motivo compartilhado).
- **59** reprovados na revisão manual das linhas com keyword judicial específica — padrões descritos nas
  observações 2 a 8 acima; motivo individual/de grupo registrado na mesma planilha (coluna "Motivo da
  sinalização").
