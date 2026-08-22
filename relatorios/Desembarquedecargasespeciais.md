# Desembarque de cargas especiais

## Resumo

- **Candidatos brutos**: 377 (Câmara 323 + Senado/Congresso 54, antes do filtro)
- **Após `--exigir-aviacao`**: 120 (Câmara 95 + Senado 25)
- **Aprovados**: 9 (7,5%)
- **Reprovados**: 111
- **Filtro usado**: `--exigir-aviacao`
- **Tipos de proposição**: predominância de PL (46), MSC (23) e RIC (16) — nenhum gap estrutural de tipo fora de escopo (REQ/RQS/OFC minoritários, 4 REQ apenas).

## Observações e decisões não óbvias

1. **Keyword `"transporte de carga"` é o dominante problema de ruído**: presente em cerca de 60 das 120 linhas, é uma frase genérica demais — bate em qualquer PL de transporte rodoviário, ferroviário, aquaviário, tarifação, tributação ou logística que use a expressão, sem relação alguma com desembarque de carga em aeroporto. Não redesenhei a keyword (já revisada pelo usuário) — tratado via curadoria.
2. **Acordos bilaterais de serviços aéreos (MSC)** — texto diplomático padronizado que autoriza voos de passageiros e carga entre o Brasil e outro país — bateram a keyword genérica sem conter qualquer dispositivo específico sobre desembarque/manuseio de carga especial ou perigosa. Reprovados como grupo (11 mensagens).
3. **Colisão de homônimo confirmada em dois grupos**: (a) "carga especial"/"carga perigosa" no vocabulário de transporte rodoviário de carga (MPV 800/2017, PLV 44/2017, MPV 832/2018, PLV 20/2018) tem sentido de carga de grande porte/peso em rodovias, nada a ver com aviação; (b) o mesmo par de termos aparece em leis ambientais (PL 4512/2021, PL 2924/2023) no sentido de resíduo/substância perigosa ao meio ambiente.
4. **`CD|MSC 379/2021`** — falso-positivo curioso: ementa é sobre outorga de rádio comunitária (nada a ver com carga); a keyword bateu em algum trecho do texto integral anexo (provavelmente um despacho padrão do mesmo lote de mensagens presidenciais), não no objeto da proposição.
5. **`CD|PL 1523/2022`** (aprovado): trata de condições mínimas para o procedimento de "embarque de carga viva em portos **e aeroportos** brasileiros" — não usa a palavra "desembarque", mas regula diretamente o manuseio de carga especial (viva) em aeroporto; mantido por dispositivo operativo real sobre o objeto do tema.
6. **`CD|RIC 3748/2025`** (aprovado, ambíguo): pede informações sobre o pouso de aeronave oficial do governo do Irã e possíveis relações envolvendo "material estratégico sensível, como urânio" — não é um requerimento formal sobre regulação de desembarque de carga, mas trata concretamente de material sensível a bordo de aeronave em solo brasileiro. Mantido aprovado por cautela de recall diante de ambiguidade genuína (não há dispositivo regulatório claro, mas o objeto é fisicamente uma carga especial desembarcando).
7. **Bloco de 5 RIC sobre baterias de lítio (`RIC 4529/2024`, `RIC 4531/2024`, `RIC 4532/2024`, `RIC 4657/2024`, `RIC 1031/2026`)** — mesma investigação parlamentar (incidente com carga dos Correios), todas pedindo informação à ANAC/CENIPA/Correios/Comunicações sobre liberação, fiscalização e regras de transporte aéreo de baterias de lítio/power banks — aprovado o grupo inteiro por ser requerimento de informação inteiramente sobre carga perigosa em aviação.
8. **`CD|RIC 4618/2024`** (aprovado, ambíguo): mesma leva investigativa do item 7, mas a ementa em si pede dados sobre a frota de aeronaves dos Correios (modelos, capacidade, "transporte de materiais") sem citar bateria de lítio nominalmente — mantido por pertencer ao mesmo requerimento em série sobre a mesma apuração de carga perigosa.
9. **`CD|PDL 726/2019`** (reprovado): contesta pontualmente incisos da Resolução ANAC 515/2019 sobre inspeção de segurança da aviação civil — enquadra-se no critério explícito de reprovação de "contestação pontual de resolução/portaria de uma agência" (HANDOFF §3-B item 4), mesmo tratando de segurança contra interferência ilícita.
10. Nenhuma linha exigiu `LOOP_STOP` (piloto com 120 linhas, muito abaixo do teto de 1000).

## Aprovados (9)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD\|PL 5221/2025 | Altera o Código Brasileiro de Aeronáutica para dispor sobre a obrigatoriedade de estrutura e equipe operacional para desembarque de cargas especiais em aeroportos — objeto exato do tema. |
| CD\|PL 1523/2022 | Estabelece condições mínimas do procedimento de embarque de carga viva em portos e aeroportos brasileiros. |
| CD\|RIC 4529/2024 | Pede à ANAC informações sobre liberação e fiscalização do transporte de baterias de lítio em aeronaves, após incidente com carga dos Correios. |
| CD\|RIC 4531/2024 | Mesmo requerimento (baterias de lítio em aeronaves), dirigido ao CENIPA/Defesa. |
| CD\|RIC 4532/2024 | Mesmo requerimento (baterias de lítio em aeronaves), dirigido aos Correios/Comunicações. |
| CD\|RIC 4618/2024 | Mesma apuração de carga dos Correios — pede dados da frota de aeronaves e transporte de materiais. |
| CD\|RIC 4657/2024 | Pede informações sobre transporte de baterias de lítio pelos Correios sem aval da ANAC. |
| CD\|RIC 1031/2026 | Pede à ANAC informações sobre novas regras para power banks (baterias de lítio) em voos. |
| CD\|RIC 3748/2025 | Pede informações ao Ministro da Defesa sobre pouso de aeronave oficial do Irã com possível material estratégico sensível (urânio) a bordo — aprovado por cautela de recall. |

## Falsos-positivos por categoria

#### 1. Menção incidental a "transporte de carga" em bill de transporte rodoviário, ferroviário, aquaviário, tarifário ou logística geral, sem relação com desembarque de carga em aeroportos (63)

CD\|PL 528/2015, CD\|PL 1458/2015, CD\|PL 2634/2015, CD\|PL 4860/2016, CD\|PL 7227/2017, CD\|PL 7425/2017, CD\|PL 9464/2018, CD\|PL 10683/2018, CD\|PL 10929/2018, CD\|RIC 3744/2018, CD\|PL 2838/2019, CD\|PL 4519/2019, CD\|PL 6093/2019, CD\|PL 2441/2020, CD\|PL 3887/2020, CD\|PL 4199/2020, CD\|PL 5421/2020, CD\|PL 3344/2021, CD\|PL 3754/2021, CD\|MPV 1051/2021, CD\|MPV 1065/2021, CD\|PDL 608/2021, CD\|MSC 208/2021, CD\|PL 2820/2022, CD\|PL 3057/2022, CD\|MPV 1112/2022, CD\|PLV 19/2022, CD\|PL 1321/2023, CD\|PL 6144/2023, CD\|PLP 12/2023, CD\|RIC 1309/2023, CD\|PL 1400/2024, CD\|PL 1759/2024, CD\|PL 2190/2024, CD\|PL 2559/2024, CD\|PL 4423/2024, CD\|PLP 44/2024, CD\|PLP 68/2024, CD\|RIC 2896/2024, CD\|RIC 3380/2024, CD\|PL 2217/2025, CD\|PL 3996/2025, CD\|RIC 5002/2025, CD\|PL 214/2026, CD\|PL 3264/2026, CD\|PL 3548/2026, CD\|MSC 369/2019, SF\|PLS 300/2015, SF\|PLS 314/2015, SF\|PLS 423/2015, SF\|PLS 448/2015, SF\|PLS 258/2016, SF\|PLS 499/2017, SF\|PLS 257/2018, SF\|PLS 261/2018, SF\|PL 3221/2019, SF\|PDL 193/2020, SF\|PL 827/2022, SF\|REQ 592/2022, SF\|PL 4567/2023, SF\|REQ 21/2023, SF\|REQ 324/2023, SF\|REQ 330/2023, SF\|PL 490/2024, SF\|PL 4423/2024

#### 2. Acordo bilateral de serviços aéreos (texto diplomático padrão que cobre transporte de passageiros e carga em geral), sem dispositivo operativo específico sobre desembarque de carga especial/perigosa (11)

CD\|MSC 205/2016 (Peru), CD\|MSC 578/2016 (Jamaica), CD\|MSC 579/2016 (Nova Zelândia), CD\|MSC 713/2016 (Peru, comércio), CD\|MSC 78/2017 (Paraguai), CD\|MSC 294/2017 (Emirados Árabes), CD\|MSC 652/2018 (Sri Lanka), CD\|MSC 758/2018 (Canadá), CD\|MSC 36/2020 (Países Baixos), CD\|MSC 172/2022 (Catar), CD\|MSC 39/2024 (Finlândia)

#### 3. Convenção/acordo marítimo internacional (IMO/OMI) sobre carga, contêineres, resíduos ou tripulação marítima — "mercadorias/carga perigosa" no sentido do transporte marítimo, não aéreo (7)

CD\|MSC 450/2016, CD\|MSC 714/2016, CD\|MSC 140/2017, CD\|MSC 499/2018, CD\|MSC 323/2023, CD\|MSC 448/2023, CD\|MSC 641/2023

#### 4. "Carga especial"/"carga perigosa" no sentido de carga rodoviária de grande porte ou resíduo ambiental perigoso (colisão de homônimo), não desembarque de carga em aeroporto (6)

CD\|MPV 800/2017, CD\|PLV 44/2017, CD\|MPV 832/2018, CD\|PLV 20/2018, CD\|PL 4512/2021, CD\|PL 2924/2023

#### 5. Contestação pontual de resolução/portaria de agência reguladora (ANTT/ANAC) sobre tema não relacionado a carga especial, sem regular a competência institucional em si (2)

CD\|PDC 675/2017 (Resolução ANTT sobre transporte rodoviário), CD\|PDL 726/2019 (Resolução ANAC 515/2019 sobre inspeção de segurança contra interferência ilícita)

#### 6. Requerimento de informação (RIC) genérico sobre "procedimentos em aeroportos" ou falha de sistema de controle/segurança do tráfego aéreo, sem menção a carga especial/perigosa no texto (4)

CD\|RIC 1513/2020, CD\|RIC 1514/2020, CD\|RIC 7626/2025, CD\|RIC 7627/2025

#### 7. Fora de escopo — assunto completamente distinto (armas de fogo, drones, animais de estimação em cabine, balonismo, profissão de segurança da aviação, minerais estratégicos, decisão do STF, rádio comunitária, tratado de comércio) com a keyword batida apenas incidentalmente (10)

CD\|PL 9902/2018 (embarque armado), CD\|PL 1996/2021 (profissão APAC), CD\|PDL 1126/2021 (ADPF 913/STF), CD\|MSC 379/2021 (rádio comunitária — ver observação 4), CD\|MSC 520/2021 (protocolo Mercosul-Colômbia), CD\|PL 692/2023 (pets em cabine), CD\|PL 3020/2025 (balonismo turístico), CD\|PL 4428/2025 (lítio como mineral estratégico, não bateria de transporte), CD\|MSC 93/2026 (acordo Mercosul-UE), SF\|PLS 495/2015 (autonomia de agências reguladoras)

#### 8. Veto parcial a projeto de lei já avaliado — mesmo padrão do grupo 1 (transporte rodoviário/ferroviário/tributário genérico do PL/MPV de origem) (6)

CN\|VET 30/2018, CN\|VET 38/2021, CN\|VET 67/2021, CN\|VET 47/2022, CN\|VET 47/2024, CN\|VET 7/2025
