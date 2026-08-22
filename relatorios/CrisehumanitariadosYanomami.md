# Crise humanitária dos Yanomami

## Resumo

- **Candidatos brutos**: 614 (Câmara 493 + Senado/Congresso 121, antes do filtro)
- **Após `--exigir-aviacao`**: 84 (Câmara 67 + Senado/Congresso 17)
- **Aprovados**: 31 (37%)
- **Reprovados**: 53
- **Filtro usado**: `--exigir-aviacao`
- **Keywords**: Yanomami, terra indígena, terra-indígena, aeromédico(s), voo(-)humanitário — já definidas em `config/keywords.json` antes desta sessão.

## Observações e decisões não óbvias

1. **Duas keywords do lote ("terra indígena" e "aeromédico") são muito mais amplas que o tema** ("Crise humanitária dos Yanomami" é sobre o episódio/crise específica dos Yanomami, não sobre política indigenista ou aviação sanitária em geral). A maioria dos 53 reprovados vem dessas duas keywords batendo em conteúdo genérico sem qualquer relação com Yanomami. Critério aplicado: aprovar só quando (a) o dispositivo operativo mira concretamente a crise/território/povo Yanomami, mesmo que embutido em lei mais ampla (ex. `PL 7057/2025`, `PL 4527/2026`), ou (b) o requerimento/RIC trata inteiramente do assunto Yanomami. Reprovar quando Yanomami aparece só como exemplo/motivação retórica numa proposição de escopo nacional genérico (ex. `PL 848/2023`, `PL 4615/2026`) ou quando a keyword bate em outro território/etnia/contexto por colisão de termo.
2. **Confirmação por texto integral em ~20 casos ambíguos**: extraí ~200 caracteres de contexto ao redor da keyword batida em `cache/textos/` (script de uso único) para decidir casos onde a ementa sozinha não bastava — ex. `MPV 1168/2023` e `MPV 1183/2023` (créditos extraordinários — confirmei que são especificamente para a operação de desintrusão/assistência em Terra Indígena Yanomami, não orçamento genérico), `RIC 5209/2025` (texto revela que é da "Comissão Externa para Acompanhar e Investigar a Crise Humanitária dos Yanomami" — sinal inequívoco), `PL 3758/2025` e `PL 7057/2025` (leis nacionais sobre garimpo ilegal, mas com dispositivo/justificativa explicitamente priorizando o Território Yanomami/Operação Asfixia).
3. **`RIC 7626/2025` e `RIC 7627/2025`** (aprovados): sobre falha nos "sistemas de controle e segurança do transporte aéreo na região amazônica" — sinalizados com `Menciona ANAC? = True`, e o contexto (falha de radar/controle habilitando voos clandestinos de garimpo) é diretamente a dimensão aviação da crise Yanomami (rotas aéreas do garimpo ilegal).
4. **Contratos de logística/limpeza em terra Yanomami (5 RICs)**: `RIC 4126/2025` e `RIC 5208/2025` tratam do mesmo contrato de R$ 15,8 milhões (ONG/remoção de lixo em terra Yanomami); `RIC 186/2025` e `RIC 191/2025` tratam do mesmo contrato com a Ambipar citando explicitamente "a crise Yanomami e Ye'kwana"; `RIC 241/2024` e `RIC 1115/2025` tratam do mesmo contrato com a empresa Voare Taxi Aéreo. Todos aprovados individualmente (RICs distintos, dirigidos a ministérios diferentes, mesmo fato).
5. **Colisão de homônimo/território (5 casos)**: keyword "terra indígena" bateu em terras indígenas de outras etnias/regiões, sem relação com os Yanomami — confirmado no texto integral quando a ementa não deixava claro.
6. **Vetos de LDO (9 casos, `CN|VET ...`)**: todos os vetos parciais a diretrizes orçamentárias anuais de 2015 a 2024 batem a keyword "terra indígena" por citarem genericamente linhas orçamentárias de proteção a terras indígenas no texto amplo da lei orçamentária — nenhum tem relação com a crise Yanomami especificamente. Mesmo padrão repetido ano a ano.
7. **`voo humanitário` capturou duas crises humanitárias diferentes**: `RIC 552/2020` (repatriação do México durante a Covid-19) e `RIC 388/2026` (repatriação dos Emirados Árabes Unidos por conflito) — nenhuma relação com os Yanomami, reprovadas.
8. Nenhum bloco exigiu `LOOP_STOP` (piloto teve 84 linhas, bem abaixo do teto de 1000). Curadoria feita em bloco único.

## Aprovados (31)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD\|RIC 230/2015 | RIC inteiramente sobre repasses de saúde para os indígenas Yanomami em Roraima/Amazonas. |
| CD\|RIC 975/2020 | Sobre a Operação Brasil Verde 2 de combate a garimpo ilegal; texto integral cita a Hutukara Associação Yanomami e o risco de Covid-19 na região do rio Mucajaí (terra Yanomami). |
| CD\|MPV 1168/2023 | Crédito extraordinário; texto confirma finalidade de desintrusão de garimpos ilegais na Terra Indígena Yanomami (decisão STF, jan/2023). |
| CD\|MPV 1183/2023 | Crédito extraordinário ao Ministério da Defesa; texto confirma destinação a medidas emergenciais na Terra Indígena Yanomami (ADPF 709). |
| CD\|RIC 5/2023 | RIC sobre a Operação Escudo Yanomami, dirigido ao Comandante da Aeronáutica. |
| CD\|RIC 392/2023 | RIC sobre o Decreto nº 11.405/2023, que trata da Emergência em Saúde Pública e combate ao garimpo ilegal no território Yanomami. |
| CD\|RIC 241/2024 | RIC sobre contratação da empresa Voare Taxi Aéreo para logística no contexto da crise Yanomami. |
| CD\|RIC 391/2024 | RIC sobre combate a aeronaves ligadas ao garimpo ilegal; texto cita explicitamente a emergência sanitária e mortes de crianças Yanomami por desnutrição. |
| CD\|RIC 1358/2024 | RIC inteiramente sobre a situação de vulnerabilidade dos indígenas Yanomami. |
| CD\|RIC 1661/2024 | RIC sobre medidas de enfrentamento à crise humanitária Yanomami. |
| CD\|RIC 3539/2024 | RIC sobre transparência de dados do Ministério da Saúde na crise dos Yanomami. |
| CD\|PL 3758/2025 | Veda destruição de bens/aeronaves apreendidos em ilícitos ambientais de mineração ilegal; justificativa cita explicitamente a Operação Asfixia (destruição de aeronaves/pistas clandestinas na Terra Indígena Yanomami em 2025). |
| CD\|PL 7057/2025 | Lei Nacional de Combate à Economia do Garimpo Ilegal; texto dá "prioridade absoluta" às ações no Território Yanomami. |
| CD\|RIC 186/2025 | RIC sobre contratos da Ambipar; texto cita explicitamente "a crise Yanomami e Ye'kwana". |
| CD\|RIC 191/2025 | Mesmo assunto do RIC 186/2025 (contratos Ambipar/crise Yanomami), dirigido a outro ministério. |
| CD\|RIC 353/2025 | RIC sobre epidemia de malária na Terra Indígena Yanomami. |
| CD\|RIC 834/2025 | RIC sobre atraso logístico em polos-base da Terra Indígena Yanomami (SESAI/AGSUS). |
| CD\|RIC 1115/2025 | RIC sobre contrato de R$ 15,8 milhões com a Voare Taxi Aéreo, mesmo contexto do RIC 241/2024. |
| CD\|RIC 4126/2025 | RIC sobre repasses a ONG; texto confirma que o convênio é para remoção de lixo em terra Yanomami. |
| CD\|RIC 5207/2025 | RIC sobre a situação dos Yanomami; sinalizado com `Menciona ANAC? = True`. |
| CD\|RIC 5208/2025 | RIC sobre contratação de ONG para retirada de lixo em terra indígena Yanomami (R$ 15,8 milhões) — mesmo contrato do RIC 4126/2025. |
| CD\|RIC 5209/2025 | RIC emitido pela Comissão Externa para Acompanhar e Investigar a Crise Humanitária dos Yanomami, sobre contratação de R$ 185 milhões pela Ministra dos Povos Indígenas. |
| CD\|RIC 5211/2025 | RIC sobre gastos com a Emergência em Saúde Pública de Importância Nacional declarada para os Yanomami. |
| CD\|RIC 7626/2025 | RIC sobre falha nos sistemas de controle/segurança do transporte aéreo na região amazônica; `Menciona ANAC? = True` — dimensão aviação da crise (voos clandestinos de garimpo). |
| CD\|RIC 7627/2025 | Mesmo assunto do RIC 7626/2025, dirigido ao Ministro de Portos e Aeroportos; `Menciona ANAC? = True`. |
| CD\|RIC 8121/2025 | RIC sobre transparência de dados do Ministério da Saúde na Crise Yanomami. |
| CD\|PL 4494/2026 | Institui programa de transporte sanitário na Amazônia (REMOÇÃO VIDA), incluindo expressamente "transporte aeromédico" como uma das ações do programa. |
| CD\|PL 4527/2026 | Institui conectividade de emergência para áreas indígenas remotas; justificativa cita explicitamente a crise humanitária Yanomami como motivação e evidência da falha de infraestrutura. |
| CD\|RIC 167/2026 | RIC sobre contrabando de ouro na Amazônia; texto confirma que o ouro ilegal tem origem principal na Terra Indígena Yanomami. `Menciona ANAC? = True`. |
| CD\|RIC 168/2026 | Mesmo assunto do RIC 167/2026 (contrabando de ouro originado do garimpo ilegal na Terra Yanomami), dirigido a outro ministério. |
| SF\|REQ 25/2025 | Requerimento de convocação da Ministra Sônia Guajajara; texto integral revela que trata de contrato de fornecimento de alimentos/insumos a 27 mil indígenas Yanomami e Ye'kwana. |

## Reprovados (53), agrupados por padrão

**Colisão de homônimo/território (5)** — keyword "terra indígena" bateu em território/etnia diferente dos Yanomami, confirmado no texto ou na ementa:
CD|PL 5335/2016 (Cinta Larga), CD|RIC 2810/2017 (Guarani-Kaiowá), CD|RIC 3468/2024 (Altamira/PA, PBA-CI de Belo Monte), CD|RIC 1100/2025 (Terra Indígena Capota/Jarina), CD|RIC 6411/2025 (Terra Indígena Katukina/Kaxinawá, rio Envira).

**Menção incidental a Yanomami em proposição de escopo nacional/genérico (4)** — confirmado no texto integral que Yanomami aparece só como exemplo/motivação retórica, sem dispositivo operativo mirando o tema:
CD|PL 848/2023 (regra genérica de extração de areia/pedra em terra indígena — Yanomami citado só em comparação de custo de voo), CD|PL 4615/2026 (procedimento genérico de execução de emendas ao Fundo Nacional de Saúde), SF|PL 2326/2022 e SF|PL 2327/2022 (porte de arma/pena para FUNAI — Yanomami citado ao lado do Vale do Javari como exemplo em fala de justificativa).

**Proposição genérica sobre terras indígenas/FUNAI/política indigenista, sem relação com a crise Yanomami (24)** — ementa e/ou texto não citam Yanomami:
CD|MPV 759/2016, CD|PLV 12/2017, CD|PL 6162/2019, CD|RIC 116/2019, CD|RIC 117/2019, CD|RIC 1479/2019, CD|RIC 365/2020, CD|RIC 1053/2020, CD|RIC 297/2021, CD|RIC 1268/2021, CD|PL 1730/2022, CD|PL 1733/2022, CD|RIC 508/2022, CD|RIC 509/2022, CD|RIC 528/2022, CD|PL 4433/2023, CD|PL 5429/2023, CD|RIC 2821/2023, CD|MPV 1209/2024 (crédito orçamentário nacional para territórios indígenas em geral, texto confirma que não cita Yanomami), CD|PL 2109/2025, CD|PL 3799/2025, SF|PLS 169/2016, SF|PDS 170/2017, SF|REQ 457/2023 (justificativa de ausência ao plenário, sem relação de conteúdo).

**Menção incidental a "aeromédico" em legislação genérica de aviação/tributação (8)** — sem relação com a crise Yanomami:
CD|PLP 156/2019, CD|PL 1004/2020, CD|PL 1252/2020, CD|PL 2952/2023, CD|PL 4419/2024, CD|PLP 44/2024, SF|PL 4567/2023 (regulação ampla da aviação comercial — "aeromédico" é um item entre vários numa lista de isenção de slot), SF|PL 3846/2025 (isenção de taxas de pouso — "aeromédico" é um item entre vários: policial, urgência, desastres).

**"Voo humanitário" em outra crise, não relacionada aos Yanomami (2)**:
CD|RIC 552/2020 (repatriação de brasileiros no México durante a Covid-19), CD|RIC 388/2026 (repatriação de brasileiros dos Emirados Árabes Unidos por conflito).

**Vetos de LDO — menção genérica/incidental a terras indígenas no texto orçamentário amplo (9)**, mesmo padrão repetido ano a ano, sem relação com a crise Yanomami:
CN|VET 1/2015, CN|VET 64/2015, CN|VET 50/2016, CN|VET 23/2017, CN|VET 43/2019, CN|VET 27/2020, CN|VET 44/2021, CN|VET 45/2022, CN|VET 1/2024.

**Sem relação com o tema (1)** — proposição sobre a Embratur (turismo), keyword bateu de forma espúria:
CD|MPV 1207/2024.
