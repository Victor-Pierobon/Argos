# Isenção das taxas de pouso, taxa de permanência e taxa de pátio

## Resumo

- **Candidatos brutos**: 58 (Câmara 45 + Senado/Congresso 13, após `--exigir-aviacao`)
- **Aprovados**: 24 (41%)
- **Reprovados**: 34
- **Filtro usado**: `--exigir-aviacao`
- Keywords pré-aprovadas incluem termos genéricos (`tarifa aeroportuária`, `tarifas aeroportuárias`) além dos três termos literais do tema — por isso o volume bruto é dominado por menções gerais a tarifas aeroportuárias, exigindo checar o texto integral (não só a ementa) de quase toda linha ambígua para separar dispositivo operativo real de menção incidental.

## Observações e decisões não óbvias

1. **Correspondência quase exata com o título do tema**: `CD|PL 1878/2025` contém no corpo do artigo a frase literal "isenção das taxas de pouso, taxa de permanência e taxa de pátio, cobradas pelos aeroportos" (para aeronaves dedicadas a transporte de órgãos/transplante) — o caso mais direto de todo o piloto.
2. **Casamento via keyword oficial da Câmara, não via texto integral**: em vários casos (ex. `CD|PL 5785/2016`, `CD|PL 7425/2017`) a keyword batia só na tag oficial de classificação da API da Câmara (campo `keywords`), não no PDF do texto integral — confirmado abrindo o texto completo, que sequer contém a palavra "aeroportuária". Tratados como reprovação por tipo de tarifa diferente ou menção puramente incidental, não como matéria real do tema.
3. **Cadeias MPV/PLV/MSC/VET da mesma matéria tratadas de forma consistente**: `CD|MPV 714/2016` + `CD|PLV 13/2016` + `CD|MSC 62/2016` (extinção do Adicional de Tarifa Aeroportuária) e `CN|VET 30/2016` (veto parcial sobre o mesmo texto) foram todos aprovados juntos, assim como `CD|MPV 1089/2021` + `CD|PLV 5/2022` + `CN|VET 30/2022` (mesmo Art. 6º sobre tarifas não pagas) e `CD|PLV 23/2020` + `CN|VET 37/2020` (mesmas medidas emergenciais de aviação civil da pandemia, alterando Lei 6.009/73).
4. **Linha entre "regime tarifário geral" (aprovado) e "tipo de tarifa diferente" (reprovado)**: aprovei bills que alteram o regime de fixação/cobrança/isenção de tarifas aeroportuárias em geral (ex. `CD|PL 5070/2016`, `CD|MPV 1089/2021`, `SF|PLS 258/2016`), já que o próprio texto de `CD|PL 859/2015` confirma que "tarifas aeroportuárias" é o termo guarda-chuva que inclui embarque/pouso/permanência. Mas reprovei quando a tarifa em jogo é de outra natureza — tarifa aérea de passagem/bilhete, tarifa de bagagem, vaga de estacionamento de veículo, tarifa de armazenagem de carga em evento cultural — porque não é o objeto do tema mesmo compartilhando o rótulo genérico "tarifa aeroportuária".
5. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 58 linhas, bem abaixo do teto de 1000).

## Aprovados (24)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|PL 859/2015 | Discute diretamente a isenção do pagamento das tarifas aeroportuárias (embarque, pouso, permanência) para aeronaves públicas. |
| CD|PL 5070/2016 | Altera Lei 6.009/73 (lei-base do tema) para exigir isonomia na fixação das tarifas aeroportuárias entre voos domésticos/internacionais. |
| CD|MPV 714/2016 | Extingue o Adicional de Tarifa Aeroportuária e altera valores das tarifas aeroportuárias. |
| CD|PLV 13/2016 | Projeto de conversão da MPV 714/2016 — mesma matéria. |
| CD|MSC 62/2016 | Mensagem de submissão da MPV 714/2016 ao Congresso — mesma matéria. |
| CD|PLV 23/2020 | Medidas emergenciais de aviação civil (covid); regime de cobrança/arrecadação das tarifas aeroportuárias, altera Lei 6.009/73. |
| CD|MPV 1089/2021 | Altera Leis 6.009/73, 7.565/86 e 11.182/2005: regime tarifário da exploração da infraestrutura aeroportuária. |
| CD|RIC 212/2021 | Requerimento inteiramente sobre remissão de débitos do Adicional de Tarifa Aeroportuária acumulados pela Infraero. |
| CD|PLV 5/2022 | Projeto de conversão da MPV 1089/2021 — mesma matéria (regime tarifário, competência da ANAC). |
| CD|PL 1958/2023 | Altera art. 7º da Lei 6.009/73 — o próprio artigo que trata da isenção de tarifas aeroportuárias. |
| CD|PL 2241/2023 | Objeto central: cobrança de tarifa aeroportuária pela permanência em áreas de embarque/desembarque além do prazo. |
| CD|PL 5788/2023 | Altera incisos VI/XIII do art. 7º da Lei 6.009/73 para estender isenções de tarifas aeroportuárias a aeronaves públicas estaduais/municipais/DF. |
| CD|RIC 566/2023 | Pergunta explícita sobre diferença de taxa de pouso/decolagem e tarifa de uso de pátio entre dois aeroportos do Rio. |
| CD|PL 1878/2025 | Frase literal "isenção das taxas de pouso, taxa de permanência e taxa de pátio" para voos de transplante de órgãos. |
| CD|PL 5366/2025 | Objeto central: restituição ao consumidor dos valores de tarifas aeroportuárias cobrados junto com a passagem. |
| CD|RIC 2206/2026 | Requerimento inteiramente sobre critérios/impactos do reajuste de tarifas aeroportuárias em 14 aeroportos. |
| SF|PLS 258/2016 | Institui novo Código Brasileiro de Aeronáutica com seção própria ("Do Regime Tarifário") sobre tarifas aeroportuárias. |
| SF|PL 3268/2020 | Altera Lei 6.009/73 para estender isenções de tarifas aeroportuárias a aeronaves públicas brasileiras. |
| SF|PL 4567/2023 | Regulação ampla da aviação comercial com dispositivos operativos sobre cálculo/reembolso de tarifa aeroportuária. |
| SF|PL 3846/2025 | Objeto central: isenção de cobrança de taxas de pouso para aeronaves civis de uso público em missões oficiais. |
| SF|PL 2692/2026 | Isenção de todas as tarifas aeroportuárias para voos de transporte de órgãos/transplante. |
| CN|VET 30/2016 | Veto parcial sobre o mesmo texto da MPV 714/2016 / PLV 13/2016 (Adicional de Tarifa Aeroportuária). |
| CN|VET 37/2020 | Veto parcial sobre o mesmo texto da PLV 23/2020 (medidas emergenciais de aviação civil). |
| CN|VET 30/2022 | Veto parcial sobre o mesmo texto da MPV 1089/2021 / PLV 5/2022 (regime tarifário). |

## Reprovados (34), agrupados por padrão

**Relatório orçamentário (MSC) que só lista "Adicional de Tarifa Aeroportuária" num glossário de siglas do documento, sem qualquer dispositivo sobre o tema** (7): CD|MSC 91/2019, CD|MSC 201/2019, CD|MSC 433/2019, CD|MSC 580/2019, CD|MSC 604/2019, CD|MSC 691/2020, CD|MSC 84/2021.

**Crédito extraordinário ao Ministério da Defesa que cita "tarifas aeroportuárias" apenas como item de despesa entre dezenas de rubricas (combustível, peças, diárias), sem dispositivo sobre isenção/regulação** (3): CD|MPV 1196/2023, CD|MPV 1264/2024, CD|MPV 1298/2025.

**Requerimento de informação (RIC) sobre privatização/concessão/leilão de aeroporto em que a tarifa aeroportuária é só uma pergunta entre várias, não o foco central do requerimento** (5): CD|RIC 3082/2017, CD|RIC 442/2021, CD|RIC 939/2021, CD|RIC 4530/2024, CD|RIC 7643/2025.

**Tarifa aeroportuária de categoria distinta da do tema (armazenagem de obras de arte durante eventos culturais), não taxa de pouso/permanência/pátio de aeronaves** (4): CD|RIC 3703/2018, CD|RIC 3704/2018, CD|RIC 3705/2018, CD|RIC 3706/2018.

**Menção incidental em texto justificativo/comparativo, sem que o dispositivo operativo do projeto (de objeto totalmente diferente) trate de tarifas aeroportuárias** (7): CD|PL 3102/2015 (preços de alimentação em aeroportos), CD|PL 7425/2017 (criação da Embratur), CD|PL 3221/2023 (FNAC como garantia de crédito), CD|PL 4737/2024 (vedação de nomeação para cargos da ANAC), SF|PLS 125/2015 (ICMS sobre transporte rodoviário), CN|VET 4/2015 (lei tributária ampla de PIS/COFINS), CN|VET 29/2024 (modernização do turismo).

**Trata de tipo de tarifa diferente do tema** (3): CD|PL 5785/2016 (tarifa aérea de passagem/bilhete — texto integral nem menciona "aeroportuária", keyword bateu só na tag oficial da Câmara), CD|PL 482/2024 (tarifa de bagagem despachada para pessoas com autismo), SF|PLS 408/2015 (vagas de estacionamento de veículos, não de aeronaves).

**Cláusula de exceção pontual em lei mais ampla (não é o objeto do dispositivo), tarifa aeroportuária citada só como detalhe de cálculo** (2): CD|PL 396/2025 (direitos do consumidor em remarcação/cancelamento de voo), CN|VET 15/2020 (alíquotas de imposto de renda).

Casos únicos:

- CD|PL 7410/2017 — colisão de homônimo: "taxa de permanência" usada em contexto de consórcio financeiro (devolução de saldo ao consorciado), não taxa aeroportuária.
- CD|PDC 597/2017 — contestação pontual de resolução da ANAC sobre assunto diverso (programas de milhagem/fidelidade), não sobre tarifas aeroportuárias.
- CD|MSC 758/2018 — acordo bilateral Brasil-Canadá de transporte aéreo: "Tarifas Aeroportuárias" aparece só como título de capítulo num sumário de temas do acordo, sem texto operativo extraído do PDF.
