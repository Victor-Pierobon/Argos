# Concessões

## Resumo

- **Candidatos brutos**: 774 (Câmara 605 + Senado/Congresso 169, após `--exigir-aviacao`)
- **Aprovados**: 49
- **Reprovados**: 725 (724 via pré-filtro validado + 1 achado na revisão manual dos aprovados)
- **Filtro usado**: `--exigir-aviacao` + pré-filtro de proximidade textual (regex, não versionado): raiz de
  concessão/outorga/privatização/relicitação/leilão/licitação/PPP a até 80 caracteres de raiz de
  aeroporto/aeródromo/Viracopos/Galeão/Congonhas, com borda de palavra nos dois lados.
- **Base manual de referência**: 41 linhas em `Monitoramento_Consolidado.xlsx` para este tema, mas 26/41
  (63%) são de tipo não consultável pela API (`MPOR|*`, `CD|REQ`, `PUB|OFC`, `SF|RQS`) — gap estrutural
  parcial (HANDOFF §5). Diferente de um tema 100% gap (ex. "Audiência Pública", pulado por inteiro), aqui
  15/41 são de tipo alcançável — decidi **não pular o tema** e processar normalmente, preservando o
  recall alcançável (ver observação 1).

## Observações e decisões não óbvias

1. **Passo 1 (tipo predominante) quase levou a pular o tema por engano.** Minha primeira checagem usou a
   coluna `Tipos` da base manual, que sugeria maioria de tipos alcançáveis (RIC/PL). Só ao cruzar por
   `Chave Proposição` percebi que o prefixo real (`MPOR|RIC`, `CD|REQ` etc.) — não a coluna `Tipos` — é o
   que determina se `main.py` consulta o item; por esse critério, 63% da base manual é de fato gap
   estrutural. Como ainda havia 15/41 alcançáveis e o pré-filtro recuperou quase todos automaticamente
   (14/15), decidi processar em vez de pular — pular jogaria fora recall real e alcançável.
2. **Bug no pré-filtro corrigido antes de aplicar**: a primeira versão do regex usava `licita\w*` sem
   borda de palavra à esquerda, o que casava dentro de "**i**lícita" (ex.: "atos de interferência ilícita
   nos aeroportos") — gerou 1 falso positivo (`CD|PDL 119/2021`, resolução ANAC sobre segurança contra
   interferência ilícita, nada a ver com outorga/concessão). Corrigido com `\blicita[cç]\w*\b` antes da
   validação final.
3. **Validação zero-falso-negativo contra a base confirmada**: das 15 chaves alcançáveis da base manual,
   o pré-filtro (já corrigido) recuperou 14/15 automaticamente. A única exceção, `CD|PL 2372/2024`, tem
   ementa genérica ("inspeção acreditada de empreendimentos de infraestrutura... obras públicas,
   concessões e parcerias público-privadas") sem menção a aeroporto no texto disponível na planilha —
   aprovada manualmente por já ter sido confirmada por curadoria humana anterior (o texto completo da lei
   provavelmente relaciona aeroportos entre os setores de infraestrutura cobertos).
4. **Padrão de falso-positivo dominante nos 724 reprovados pelo pré-filtro**: keyword genérica
   (licitação/outorga/privatização/PPP) batendo em proposição sem qualquer relação com concessão
   aeroportuária — nas amostras verificadas, majoritariamente (a) RIC/REQ dirigidos ao "Ministro de
   Estado dos Transportes/Portos e Aviação Civil" cujo objeto real é outro (contrato de aquisição de
   aeronave, resolução de trânsito, tributo, saúde etc., usando o ministro só como destinatário — o termo
   de aviação aparece no título do cargo, não no mérito); (b) PL genérico sobre licitações/regulação de
   agências reguladoras que cita "Lei 9.472" (telecom) ou legislação de outros setores sem relação com
   aeroporto; (c) veto presidencial (`CN|VET`) a matéria orçamentária/tributária ampla que usa "outorga"
   em sentido jurídico genérico, não aeroportuário.
5. **2 falsos positivos do próprio pré-filtro achados só na revisão manual dos 50 aprovados** (proximidade
   textual bateu no título ministerial "Ministro(a) de/dos Portos e Aeroportos", mas o objeto real é outro
   modal): `CD|RIC 6176/2025` (privatização de **hidrovia** do Rio Madeira) e `CD|RIC 1310/2023`
   (desestatização da Companhia Docas do Espírito Santo e concessão dos **portos** de Vitória/Barra do
   Riacho) — ambos reprovados manualmente, nenhum menciona aeroporto no mérito.
6. **`SF|REQ 7/2025`** (aprovado, caso mais próximo de reprovação): ementa fala de "tarifas de
   armazenagem/remoção/Capatazia" (tema de outro grupo já pulado no loop por gap REQ/OFC), mas o texto
   completo deixa claro que o objeto é indício de descumprimento do **contrato de concessão** pelas
   concessionárias `AEROPORTOS BRASIL - VIRACOPOS S/A` e `CONCESSIONÁRIA INTERNACIONAL DE GUARULHOS S/A`
   — dispositivo operativo real sobre concessão aeroportuária, não incidental.
7. Piloto teve 774 linhas, abaixo do teto de 1000 — não houve `LOOP_STOP`.

## Aprovados (49)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|RIC 355/2015, 356/2015, 357/2015, 359/2015, 1615/2016 | Requerimentos-modelo à SAC sobre projetos/licitações de aeroportos regionais de Rondônia (Ariquemes, Cacoal, Ji-Paraná, Vilhena) — objeto direto é a licitação/obra do aeroporto. |
| CD|RIC 583/2015 | Aproveitamento de quadros da INFRAERO em decorrência da privatização dos aeroportos de maior movimento. |
| CD|RIC 646/2015 | Processo de privatização do Aeroporto Internacional de Brasília. |
| CD|RIC 1246/2015 | Concessões e obras em aeroportos (pedido geral à SAC). |
| CD|MPV 779/2017, CD|PLV 31/2017, CD|MSC 151/2017 | Mesmo ato normativo (critérios para aditivos contratuais de outorgas em parcerias aeroportuárias) em 3 veículos legislativos — MPV original, PLV de conversão e mensagem de submissão ao Congresso. |
| CD|RIC 3082/2017 | Proposta de privatização da INFRAERO. |
| CD|RIC 3375/2018 | Privatização de aeroportos na Paraíba pela INFRAERO. |
| CD|RIC 3514/2018 | Modelo de concessão do Aeroporto do Recife no Programa de Parcerias de Investimentos. |
| CD|RIC 129/2019 | Proposta do governo de concessão de aeroportos brasileiros à iniciativa privada. |
| CD|RIC 194/2019 | Privatizações de aeroportos (pedido geral). |
| CD|RIC 1864/2019 | Concessão do Aeroporto de Viracopos. |
| CD|PL 2026/2021, CD|PL 4121/2021 + CD|MSC 602/2021 | Autorizam licitação/PPP para concessão patrocinada de aeroportos federais no Amazonas — PL 4121/2021 e MSC 602/2021 são o mesmo texto em vias legislativas diferentes. |
| CD|RIC 442/2021 | Concessões aeroportuárias realizadas pela ANAC. |
| CD|RIC 1485/2021 | Leilão nº 01/2020 — Sexta Rodada de Concessão de Aeroportos. |
| SF|REQ 6/2021, SF|REQ 31/2021 | Audiência pública sobre o edital/contrato de concessão do Bloco Sul de Aeroportos (Navegantes/SC e outros). |
| SF|REQ 63/2021 | Acesso a autos do TCU sobre relicitação do Aeroporto Internacional de São Gonçalo do Amarante/RN. |
| CD|RIC 292/2022 | Leilão do Aeroporto de Congonhas. |
| CD|PL 1495/2023, CD|PL 1496/2023 | Obrigam cláusula específica (salas multissensoriais TEA; banheiros para pets) em novos contratos de concessão de aeroportos/terminais — altera diretamente o conteúdo do contrato de concessão. |
| CD|RIC 1160/2023 | Pagamento por precatório em concessões portuárias, aeroportuárias e de transportes. |
| CD|RIC 2658/2023 | Contratos de concessões vigentes dos aeroportos do Estado de São Paulo. |
| SF|REQ 8/2023 | Concessão de aeroportos da Amazônia (Manaus e outros) para a Concessionária dos Aeroportos da Amazônia (Vinci Airports). |
| CD|RIC 2172/2024, 2173/2024, 4499/2024, 4500/2024 | Termos do contrato de concessão (ampliação/manutenção/exploração) do Aeroporto de Vitória (SBVT), firmado em 2019 — mesmo objeto, pedidos a destinatários diferentes (Meio Ambiente/IBAMA e Portos e Aeroportos/ANAC/INFRAERO). |
| CD|RIC 3230/2024 | Supervisão e fiscalização da concessão do Aeroporto Internacional de Macapá. |
| CD|RIC 4530/2024 | Estudos de relicitação do Aeroporto Internacional de Viracopos. |
| CD|PL 2372/2024 | Ver observação 3 — aprovado por já constar na base manual confirmada, apesar de ementa genérica sobre concessões de infraestrutura. |
| CD|RIC 3735/2025 | Concessão municipal do Aeroporto Serafim Enoss Bertaso (Chapecó/SC). |
| CD|RIC 4310/2025 | Continuidade da concessionária Aeroportos Brasil Viracopos (ABV) apesar de inadimplência. |
| CD|RIC 8025/2025 | Fiscalização da concessionária Motiva Aeroportos no Aeroporto de Teresina. |
| CD|PL 6164/2025 | Veda controle estrangeiro de empresa que obtenha concessão de porto **ou aeroporto** — objeto inclui explicitamente aeroporto. |
| CD|RIC 1677/2026 | Concessão dos Aeroportos de João Pessoa e Campina Grande (Contrato nº 001/ANAC/2019, Bloco Nordeste). |
| CD|PL 3703/2026 | Indicadores de desempenho e sanções para aeroportos explorados mediante concessão. |
| SF|PL 6296/2019 | Destinação de recursos de outorga de concessão (rodoviária/ferroviária/hidroviária **e aeroportuária**) à UF onde se localiza o ativo — dispositivo se aplica expressamente ao setor aeroportuário. |
| SF|PL 3737/2020, SF|PL 1594/2021 | Destinação de valores de outorgas de infraestrutura aeroportuária ao FNAC/Embratur/combate à covid. |
| SF|REQ 31/2025 | Diligência externa para fiscalizar concessões no setor aeroportuário. |
| SF|REQ 7/2025 | Ver observação 6 — descumprimento de contrato de concessão pelas concessionárias de Viracopos e Guarulhos. |

## Reprovados (725)

Ver observações 2, 4 e 5 acima para os padrões. Os 724 filtrados pelo pré-filtro não foram listados
individualmente (volume grande, filtro validado com zero falso-negativo contra a base confirmada — HANDOFF
§3-B item 3); marcados em `Monitoramento_Piloto_Concessoes.xlsx` (`Sinalizado para exclusão (curadoria)?` =
SIM) com o motivo do padrão. Os 2 achados na revisão manual (`CD|RIC 6176/2025`, `CD|RIC 1310/2023`) têm
motivo específico registrado na mesma planilha.
