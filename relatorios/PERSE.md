# PERSE — Programa Emergencial de Retomada do Setor de Eventos

**Flag usada:** `--exigir-aviacao`
**Piloto gerado:** 639 linhas (Câmara 5092→492 candidatos, Senado+Congresso 827→147, após filtro de aviação)
**Aprovados:** 7
**Reprovados:** 632

## Aprovados (7)

Todas mexem direta e operativamente na Lei nº 14.148/2021 (que instituiu o PERSE) ou tratam
diretamente do setor de eventos em crise pandêmica:

- `CD|MPV 1147/2022` — altera a Lei 14.148/2021 (PERSE), zera PIS/Cofins sobre transporte aéreo regular
- `CD|MSC 675/2022` — encaminha ao Congresso a MPV 1147/2022 acima (íntegra sobre o PERSE)
- `CD|PLV 9/2023` — projeto de lei de conversão da MPV 1147/2022, altera a Lei 14.148/2021
- `CN|VET 11/2023` — veto parcial ao PLV 9/2023 acima
- `CD|PL 1915/2024` — altera a Lei 14.148/2021 para estender medidas às enchentes do RS/2024
- `CD|PL 2010/2024` — altera a Lei 14.148/2021 para ações emergenciais às enchentes do RS/2024
- `CD|MPV 948/2020` — regula diretamente cancelamento/reembolso de serviços do setor de
  turismo/eventos durante a pandemia (predecessora do PERSE; decisão conservadora, favorecendo
  recall — não cita "PERSE" por ainda não existir a lei, mas regula o mesmo objeto do tema)

## Reprovados (632) — motivos por padrão

**1. Colisão de palavra genérica "turismo"/"benefício fiscal" (596 linhas).** As keywords
`turismo`, `beneficio fiscal` e `beneficios fiscais` são termos amplos demais e capturam qualquer
proposição que toque em turismo, aviação, tributação geral ou acordos internacionais — sem
nenhuma relação com o PERSE. Amostra de ~300 linhas confirmou zero acertos verdadeiros nesse
grupo (nenhuma menciona PERSE, "programa emergencial" ou "setor de eventos"); a maioria é de
2015-2019, antes de o PERSE existir (lei de maio/2021), e o restante (pós-2021) trata de temas
completamente distintos (acordos de serviços aéreos, tributação de ICMS/IPI/IOF em geral, criação
de rotas turísticas, RICs sobre viagens de ministros, etc.). Reprovado em bloco, sem revisão
linha a linha individual (mesmo espírito do pré-filtro validado de HANDOFF §3-B item 3).

**2. Menção incidental em relatório orçamentário de rotina (24 linhas).** Mensagens do Poder
Executivo que encaminham o "Relatório de Avaliação de Receitas e Despesas Primárias" bimestral
(exigido pela LDO) ou vetos/mensagens de encaminhamento de matérias orçamentárias amplas. O PERSE
aparece nesses documentos apenas como um item de renúncia fiscal entre dezenas de outros, sem
nenhum dispositivo operativo sobre o programa. Chaves: `CD|MSC 91/2019`, `CD|MSC 201/2019`,
`CD|MSC 604/2019`, `CD|MSC 406/2020`, `CD|MSC 691/2020`, `CD|MSC 158/2021`, `CD|MSC 218/2021`,
`CD|MSC 351/2021`, `CD|MSC 605/2021`, `CD|MSC 109/2022`, `CD|MSC 232/2023`, `CD|MSC 488/2023`,
`CD|MSC 605/2023`, `CD|MSC 97/2024`, `CD|MSC 219/2024`, `CD|MSC 189/2024`, `CD|MSC 612/2024`,
`CD|MSC 1113/2024`, `CD|MSC 596/2025`, `CD|MSC 1350/2025`, `CD|MSC 210/2026`, `CD|MSC 433/2026`,
`CD|MSC 623/2026`, `CN|VET 44/2021`.

**3. Colisão de homônimo com outro "programa emergencial" (12 linhas).** A expressão genérica
"programa emergencial" bateu em proposições sobre programas completamente distintos do PERSE:
créditos extraordinários setoriais, PEASA (algodão), PERBE (retorno de brasileiros do exterior),
Plano Brasil Soberano, subvenção a diesel, e pedidos de informação genéricos sobre setores da
economia impactados pela pandemia (sem foco no setor de eventos). Chaves: `CD|MPV 686/2015`,
`CD|PLV 14/2015`, `CD|PL 7691/2017`, `CD|PLP 167/2020`, `CD|RIC 1190/2020`, `CD|PL 2020/2024`,
`CD|MPV 1213/2024`, `CD|MPV 1218/2024`, `CD|MPV 1309/2025`, `CD|MPV 1363/2026`,
`SF|PL 2816/2020`, `SF|PL 4813/2020`.

## Observações

- Tipo de proposição predominante na base: PL (272), RIC (93), MSC (75), VET (44), REQ (38),
  MPV (28) — não é caso do gap estrutural de §5 do HANDOFF (não majoritariamente REQ/RQS/OFC).
- Decisão de julgamento registrada: `CD|MPV 948/2020` foi aprovada mesmo sem citar "PERSE"
  literalmente (a lei ainda não existia), por regular diretamente o mesmo objeto do tema
  (crise do setor de eventos/turismo). `CD|PL 2020/2024` foi reprovada apesar de citar
  "programa emergencial" e ser bill-irmã de `CD|PL 2010/2024` (aprovada), porque sua ementa não
  cita a Lei 14.148/2021 e trata de "eventos climáticos" (enchentes), não do setor de eventos —
  colisão de sentido da palavra "eventos".
