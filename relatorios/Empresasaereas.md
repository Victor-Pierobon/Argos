# Empresas aéreas

## Resumo

- **Candidatos brutos**: 5.052 (Câmara) + 1.021 (Senado+Congresso), reduzidos após `--exigir-anac` para 312 + 52 = **364 linhas no piloto**.
- **Aprovados**: 281 (77%)
- **Reprovados**: 83 (23%)
- **Filtro usado**: `--exigir-anac`
- **Base manual de referência**: 12 linhas em `Monitoramento_Consolidado.xlsx` (5 em `OFC`, "Não se aplica", fora de escopo; 1 linha claramente incorreta/desalinhada no consolidado — `MPOR|REQ 40/2025` sobre "Moção de Louvor" a um funcionário, sem relação com o tema, ignorada). Das 6 proposições reais restantes, **4 foram reencontradas** no piloto (`CD|RIC 153/2022`, `CD|RIC 737/2025`, `CD|RIC 838/2025`, `CD|PL 5126/2025` via `"intervencao"` — ver item 1). **2 não foram encontradas** (gap de recall, ver item 2): `CD|RIC 859/2024` (cita "CONVIASA", companhia estrangeira não coberta pelas keywords de empresa) e `SF|PL 6017/2025` (usa a frase "empresas aéreas", que não está na lista de keywords — só há "companhia aérea"/"empresa de aviação").

## Observações e decisões não óbvias

1. **Keywords fracas (`"intervenção"`, `"falência"`, `"azul"`, `"gol"`) colidem muito**: sozinhas (sem nenhuma keyword forte tipo "companhia aérea"/nome de empresa), essas 4 keywords bateram em 62 linhas, das quais só 10 eram relevantes de fato. `"azul"`/`"gol"` colidem com a cor e o substantivo comum ("gol" de futebol, "objetivo"); `"intervenção"`/`"falência"` são termos jurídicos genéricos que aparecem em qualquer lei sobre governança de agências reguladoras, resolução bancária, leis tributárias/orçamentárias etc. Todas as 62 linhas foram lidas individualmente (ementa completa) para decidir, não em bloco — volume pequeno o suficiente para não precisar de pré-filtro.
2. **Gap de keyword confirmado, não corrigido nesta sessão**: `SF|PL 6017/2025` ("...pelas empresas aéreas") não bateu em nenhuma keyword porque a lista tem "empresa de aviação"/"companhia aérea" mas não a variante literal "empresa aérea"/"empresas aéreas" (o nome do próprio tema). A instrução da sessão foi usar a keyword list como veio, revisada pelo usuário, sem remontá-la — registro aqui como possível ajuste futuro (adicionar "empresa aérea"/"empresas aéreas" à lista recuperaria esse caso e possivelmente outros).
3. **Bilhetes de sustação de resolução/portaria da ANAC (PDC/PDS/PDL "susta...") sempre reprovados**: 17 proposições (13 na Câmara, 4 no Senado) contestam pontualmente resoluções da ANAC (majoritariamente a Resolução 400/2016, sobre condições gerais de transporte aéreo). Segue-se HANDOFF §3-B item 4 literalmente ("contestação pontual de resolução/portaria de uma agência" = reprovar, exceto se o tema for sobre competência institucional — não é o caso aqui) mesmo quando o conteúdo da resolução contestada é sobre obrigações de companhias aéreas perante passageiros — a ação legislativa em si é controle político sobre a agência, não regulação direta do setor.
4. **Acordos bilaterais de Serviços Aéreos (Mensagens/MSC) sempre reprovados**: 9 mensagens de acordo bilateral (Jamaica, EAU, UE, Canadá, Bahrein, Grécia, Finlândia, Sérvia, Portugal) batem via "companhia aérea"/"transportadora aérea" porque esse é o termo do tratado para o transportador designado — boilerplate, não dispositivo específico sobre o setor. Esses acordos pertencem ao tema já concluído "Acordo Aéreo"; reprovados aqui para não duplicar escopo. **Exceção aprovada**: `CD|MSC 766/2020` não é um acordo bilateral, é a submissão ao Congresso da MP 1.024/2020 (prorrogação de medidas emergenciais de socorro à aviação civil na pandemia) — mantido pois é dispositivo real de apoio ao setor.
5. **Escopo do tema é mais amplo do que "eventos de empresa" (falência/intervenção/M&A)**: a maior parte dos 364 candidatos é legislação de proteção ao consumidor que regula diretamente a conduta das companhias aéreas (cobrança de bagagem, milhagem, arrependimento, transporte de animais, PDCs sobre tarifas, RICs sobre fiscalização da ANAC sobre companhias). Confirmado pela base manual: `SF|PL 6017/2025` (regra sobre uso de banheiro por passageiros) já estava classificada em "Empresas aéreas", não em um tema de "Direitos do Passageiro" à parte — então esse tipo de proposição foi tratado como dentro do escopo, não excluído por "pertencer a outro tema".
6. **`CD|MPV 1089/2021`/`CN|VET 30/2022`** (aprovados): a MP que se tornou a Lei 14.368/2022, reforma abrangente do transporte aéreo (leasing de aeronaves, revisão regulatória pós-pandemia) — aprovado como "dispositivo operativo real mesmo embutido em lei mais ampla" (HANDOFF §3-B item 4); o veto parcial companheiro também aprovado pela mesma razão.
7. **`CD|PLV 13/2016`/`CN|VET 30/2016`** (aprovados): eleva de 20% para 49% o limite de capital estrangeiro com direito a voto em companhias aéreas brasileiras — regulação direta da estrutura societária do setor, aprovado mesmo batendo só via keyword fraca "falência" (colisão de keyword, mas conteúdo real é on-topic).
8. **`CD|PL 5126/2025`** (aprovado, só bateu via "intervenção"): permite que empresas aéreas estrangeiras autorizadas ofereçam serviços de cabotagem — ementa usa literalmente "empresas aéreas estrangeiras", ilustra o gap de keyword do item 2.
9. Nenhum bloco exigiu pré-filtro automático (maior grupo de ruído homogêneo, "susta resolução ANAC", tinha só 17 linhas — abaixo do limiar que justificaria automação); piloto teve 364 linhas, abaixo do teto de 1.000 do circuito de segurança.

## Aprovados (281)

Lista completa de 281 proposições aprovadas disponível na aba de mesclagem em `Monitoramento_ANAC_Definitivo.xlsx` (filtrar por `Tema = "Empresas aéreas"`). Não reproduzida aqui por volume — ver seção "Reprovados" abaixo para os 83 casos excluídos com motivo.

## Reprovados por categoria (83)

#### 1. Susta resolução/portaria da ANAC (contestação pontual, não dispositivo operativo) (17)

Contestam pontualmente a Resolução ANAC 400/2016 (ou outras resoluções/portarias) via Decreto Legislativo — ato de controle político sobre a agência, não regulação direta do setor (HANDOFF §3-B.4).

CD|PDC 563/2016, CD|PDC 564/2016, CD|PDC 565/2016, CD|PDC 575/2016, CD|PDC 583/2017, CD|PDC 591/2017, CD|PDC 594/2017, CD|PDC 597/2017, CD|PDC 765/2017, CD|PDC 891/2018, CD|PDC 929/2018, CD|PDC 1018/2018, CD|PDL 424/2019, SF|PDS 89/2016, SF|PDS 90/2016, SF|PDS 101/2018, SF|PDL 137/2026

#### 2. Acordo bilateral de Serviços Aéreos — pertence ao tema "Acordo Aéreo" (9)

Mensagens de acordo bilateral de serviços aéreos; "companhia/transportadora aérea" é termo boilerplate do tratado (transportador designado), não dispositivo específico sobre o setor.

CD|MSC 578/2016 (Jamaica), CD|MSC 294/2017 (Emirados Árabes), CD|MSC 296/2017 (União Europeia), CD|MSC 758/2018 (Canadá), CD|MSC 393/2019 (Bahrein), CD|MSC 392/2022 (Portugal), CD|MSC 443/2023 (Grécia), CD|MSC 39/2024 (Finlândia), CD|MSC 480/2024 (Sérvia)

#### 3. Colisão de keyword genérica/homônimo — assunto real é outro (51)

`"azul"`/`"gol"` colidem com a cor/substantivo comum; `"intervenção"`/`"falência"` são termos jurídicos genéricos sem relação com o setor aéreo neste contexto. Assuntos reais: VANTs/drones (regulação, uso policial/agrícola), governança geral de agências reguladoras, leis tributárias/orçamentárias/relatórios fiscais ao Congresso, acordos bilaterais de serviços aéreos (mesmo padrão do grupo 2, mas via keyword fraca), leis penais/administrativas genéricas, programas sociais sem relação com aviação.

CD|PL 16/2015, CD|PL 1233/2015, CD|PL 1539/2015, CD|PL 2910/2015, CD|MPV 667/2015, CD|RIC 652/2015, CD|PLV 14/2016, CD|MSC 458/2016, CD|MSC 713/2016, CD|PDC 820/2017, CD|MSC 583/2018, CD|MSC 586/2018, CD|MSC 587/2018, CD|PL 1829/2019, CD|PLP 281/2019, CD|PDL 726/2019, CD|MSC 91/2019, CD|MSC 201/2019, CD|MSC 433/2019, CD|MSC 580/2019, CD|MSC 604/2019, CD|PL 3757/2020, CD|MSC 36/2020, CD|PLP 67/2021, CD|MSC 520/2021, CD|PL 4958/2024, CD|PLP 108/2024, CD|PL 1822/2025, CD|PL 3012/2025, CD|PL 5070/2025, CD|PL 5071/2025, CD|PL 6251/2025, CD|PLP 36/2025, CD|PL 762/2026, CD|PL 2684/2026, CD|RIC 127/2026, CD|RIC 1417/2026, CD|RIC 2282/2026, CD|MSC 609/2026, SF|PLS 306/2015, SF|PLS 361/2015, SF|PLS 387/2015, SF|PLS 495/2015, SF|PLS 508/2015, SF|PLS 499/2017, SF|PL 3835/2019, SF|PL 827/2022, SF|PL 508/2024, CN|VET 16/2021, CN|VET 7/2025, CN|VET 8/2026

#### 4. Menção incidental, sem dispositivo operativo sobre o setor (6)

| Chave Proposição | Motivo da exclusão |
|---|---|
| CD|RIC 105/2022 | Pedido de informação é inteiramente sobre a INFRAERO (administradora de aeroportos), não sobre empresa aérea. |
| CD|PL 3603/2025 | Companhias aéreas aparecem só como uma das instituições num mecanismo genérico de execução de dívida alimentar, sem dispositivo específico sobre o setor. |
| CD|RIC 1686/2026 | Pedido de informação é sobre o bloqueio orçamentário da própria ANAC (órgão), não sobre empresas aéreas. |
| SF|PL 361/2023 | Tipifica crimes de lesão corporal/ameaça a bordo de aeronave — direito penal sobre conduta de passageiros, não regulação de empresas aéreas. |
| SF|REQ 8/2026 | Audiência pública sobre irregularidade de drones agrícolas; colisão via menção ao SINDAG na lista de convidados. |
| CN|VET 4/2015 | Veto a lei tributária ampla (~80 leis alteradas); menção à Lei 7.565/1986 é uma entre dezenas, sem dispositivo específico sobre empresas aéreas. |
