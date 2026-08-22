# Fadiga

## Resumo

- **Candidatos brutos**: 1939 (Câmara: 1594 → 147 após `--exigir-aviacao`; Senado+Congresso: 345 → 51 após `--exigir-aviacao`)
- **Total piloto**: 198
- **Aprovados**: 10 (5%)
- **Reprovados**: 188
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: apenas 1 linha em `Monitoramento_Consolidado.xlsx` para o tema (tipo `REQ`), volume baixo demais para indicar gap estrutural de tipo de proposição (§5 do HANDOFF) — não foi motivo para pular o tema.

## Observações e decisões não óbvias

1. **Radar original do SIGALEI exige um terceiro grupo AND** (`radares_sigalei_reescritos.md` linha 218): `(fadiga | jornada de trabalho | hora de voo | descanso | "RBAC 117" | tempo de voo) + (tripulação | tripulante | aeronauta | piloto)`, além do grupo de contexto de aviação. A flag `--exigir-aviacao` do `main.py` só reproduz o segundo grupo (contexto de aviação), não o terceiro (tripulação/piloto) — por isso o piloto veio com taxa de aprovação muito baixa (5%): a maioria das keywords (`descanso`, `jornada de trabalho`, `fadiga`, `horas de voo`) são palavras comuns do português que aparecem em qualquer lei trabalhista, requerimento sobre uso de aeronave oficial, ou convenção marítima, sem relação com fadiga de tripulação de voo. Apliquei o terceiro grupo do radar original manualmente na curadoria (conferindo o texto integral de cada candidato plausível em `cache/textos/`) para decidir aprovação — não é um "pré-filtro automático" no sentido do HANDOFF, foi checagem individual guiada pela keyword batida.
2. **Checagem de recall (HANDOFF §3-B item 6)**: busquei `"RBAC 117"` (0 ocorrências) e `"gerenciamento de risco de fadiga"/"gestão da fadiga"/"SGRF"` (1 ocorrência: `CD|PL 5070/2025`, já capturado no piloto e reprovado — campanha nacional de sono saudável, sem relação com tripulação) em todo `cache/textos/`. Não há indício de proposição relevante fora do piloto por falta de keyword.
3. **Família "Projeto Aviador"** (`CD|PL 4873/2016`, `CD|PL 602/2021`, `CD|PL 4799/2025`) e **`CD|PL 2688/2019`** (altera o Código Brasileiro de Aeronáutica): todos contêm a mesma cláusula operativa — responsabilidade do Comandante quanto ao "cumprimento da regulamentação profissional tocante à jornada de trabalho, limites de voo, repouso e alimentação a bordo" — confirmada no texto integral, não aparecia na ementa. Aprovados apesar de a ementa não citar fadiga/jornada explicitamente (HANDOFF §3-B item 4, "dispositivo operativo real... mesmo embutido em lei mais ampla").
4. **`CD|PL 6932/2017` e `CD|PL 3111/2019`** (mesmo texto, resubmissão): exigem registro em livro de bordo dos "totais de tempo de voo, jornada e de autonomia prevista" dos tripulantes — dispositivo operativo específico, aprovados.
5. **`CD|PL 3020/2025`** (balonismo turístico): texto integral cita fadiga como causa de incapacitação do tripulante em voo ("capacidade de qualquer tripulante esteja significativamente reduzida por fadiga") — aprovado por tratar de fadiga de tripulação, mesmo em modalidade de aviação não convencional (balão).
6. **`CD|PL 3068/2025`** (balões de ar quente comercial), tema irmão de #5: reprovado — "horas de voo" ali é item de livro de manutenção/registro, não cláusula de jornada/descanso de tripulante.
7. **`CD|PL 2166/2021`** (TARP): "horas de voo" é requisito mínimo de experiência para certificação do piloto (300h), não limite de jornada/descanso — homônimo, reprovado.
8. **Nenhuma linha exigiu `LOOP_STOP`** (piloto teve 198 linhas, abaixo do teto de 1000).

## Aprovados (10)

| Chave Proposição | Ementa |
|---|---|
| CD|RIC 251/2015 | Requer informações ao Senhor Ministro de Estado do Trabalho e Emprego sobre o controle da Jornada de Trabalho dos Pilotos Comerciais. |
| CD|RIC 252/2015 | Requer informações ao Senhor Ministro de Estado da Defesa sobre o controle da Jornada de Trabalho dos Pilotos Comerciais. |
| CD|RIC 253/2015 | Requer informações ao Senhor Ministro de Estado da Secretaria de Aviação Civil da Presidência da República sobre o controle da Jornada de Trabalho dos Pilotos Comerciais. |
| CD|PL 4873/2016 | Dispõe sobre o exercício da profissão de Aviador e toma outras providências. |
| CD|PL 6932/2017 | Prevê sanções para quem comprometa a boa ordem, a disciplina ou ponha em risco a segurança da aeronave ou das pessoas e bens a bordo. |
| CD|PL 2688/2019 | Estabelece procedimento de despacho de arma de fogo e munições em voo doméstico regular. |
| CD|PL 3111/2019 | Prevê sanções para quem comprometa a boa ordem, a disciplina ou ponha em risco a segurança da aeronave ou das pessoas e bens a bordo. |
| CD|PL 602/2021 | Dispõe sobre o exercício da profissão de Aviador. |
| CD|PL 3020/2025 | Dispõe sobre a regulamentação da atividade de balonismo turístico e comercial no território nacional e dá outras providências. |
| CD|PL 4799/2025 | Dispõe sobre a regulamentação da profissão de aviador, estabelece normas para seu exercício profissional e dá outras providências. |

## Falsos-positivos por categoria

#### 1. Homônimo "horas de voo" — custo/logística de missão específica, registro de manutenção ou requisito de experiência (não jornada/descanso de tripulação) (41)

Na maioria dos casos é um RIC pedindo custo, itinerário ou justificativa de uso de aeronave oficial (FAB, avião presidencial, drones) e o número de "horas de voo" ali é uma métrica de custo/logística da missão, não o limite de jornada/descanso regulado pelo tema. Também inclui casos de "horas de voo" como item de registro de manutenção ou como requisito mínimo de experiência para certificação de piloto — sentido regulatório diferente do tema.

CD|PL 1493/2024, CD|PL 1496/2024, CD|PL 2166/2021, CD|PL 2252/2024, CD|PL 2454/2025, CD|PL 3068/2025, SF|PL 6412/2025, CD|PL 6772/2016, CD|PL 848/2023, SF|PLS 306/2015, SF|REQ 161/2025, CD|RIC 1039/2023, CD|RIC 1327/2020, CD|RIC 1738/2026, CD|RIC 1740/2026, CD|RIC 2218/2025, CD|RIC 223/2026, CD|RIC 230/2015, CD|RIC 318/2026, CD|RIC 3757/2025, CD|RIC 3914/2025, CD|RIC 3916/2025, CD|RIC 4/2025, CD|RIC 4098/2025, CD|RIC 4099/2025, CD|RIC 4149/2025, CD|RIC 4169/2024, CD|RIC 42/2022, CD|RIC 4576/2024, CD|RIC 491/2026, CD|RIC 5242/2025, CD|RIC 5244/2025, CD|RIC 5716/2025, CD|RIC 6076/2025, CD|RIC 631/2026, CD|RIC 696/2021, CD|RIC 754/2024, CD|RIC 755/2024, CD|RIC 895/2015, CD|RIC 896/2015, CD|RIC 897/2015

#### 2. Menção incidental de "descanso"/"jornada de trabalho"/"fadiga" em lei trabalhista geral, saúde pública ou outro setor sem relação com tripulação de aeronave (134)

Palavras comuns que batem em CLT, aposentadoria, bem-estar animal, segurança privada, ECA, sono/saúde mental, terceirização, transporte rodoviário, RICs sobre temas diversos (indígena, FUNAI, meio ambiente) etc. — nenhuma menção a tripulação, aeronauta ou piloto no contexto do dispositivo.

CD|MPV 1203/2023, CD|MPV 1286/2024, CD|MPV 805/2017, CD|MPV 849/2018, CD|MPV 905/2019, CD|MPV 922/2020, CD|MSC 914/2025, SF|PDL 268/2026, CD|PDL 426/2023, CD|PEC 8/2025, SF|PEC 9/2017, CD|PL 1035/2025, CD|PL 1035/2026, CD|PL 1269/2024, CD|PL 1295/2022, CD|PL 1315/2026, SF|PL 139/2022, CD|PL 1466/2025, CD|PL 1838/2026, SF|PL 1914/2019, CD|PL 2010/2024, CD|PL 2020/2024, CD|PL 2130/2024, CD|PL 2135/2023, SF|PL 2326/2022, SF|PL 2327/2022, CD|PL 2369/2015, CD|PL 2377/2022, CD|PL 2388/2026, CD|PL 2627/2025, CD|PL 2661/2025, CD|PL 2820/2022, CD|PL 2838/2019, CD|PL 2874/2021, CD|PL 2964/2020, CD|PL 3216/2025, CD|PL 3289/2019, CD|PL 339/2025, CD|PL 3501/2015, CD|PL 3544/2021, CD|PL 3572/2020, CD|PL 3628/2025, SF|PL 363/2023, CD|PL 3646/2026, CD|PL 3655/2024, CD|PL 3664/2026, CD|PL 3733/2026, CD|PL 3801/2019, CD|PL 3935/2020, CD|PL 3956/2015, CD|PL 4086/2026, CD|PL 4221/2026, CD|PL 4252/2015, CD|PL 4253/2015, CD|PL 4304/2020, CD|PL 4565/2019, CD|PL 4664/2020, CD|PL 48/2022, SF|PL 4804/2019, CD|PL 4860/2016, SF|PL 490/2024, CD|PL 5070/2025, CD|PL 5071/2025, CD|PL 5141/2023, CD|PL 534/2015, CD|PL 5384/2023, SF|PL 5516/2023, CD|PL 5622/2020, CD|PL 611/2026, CD|PL 6170/2025, CD|PL 6253/2019, CD|PL 6442/2016, CD|PL 6592/2016, CD|PL 6601/2025, CD|PL 661/2015, CD|PL 733/2025, CD|PL 7969/2017, CD|PL 824/2025, SF|PL 827/2022, CD|PL 838/2026, SF|PL 859/2023, CD|PL 9464/2018, CD|PL 967/2020, CD|PLP 122/2026, CD|PLP 239/2025, CD|PLP 240/2025, CD|PLP 245/2019, SF|PLP 274/2020, SF|PLS 116/2015, SF|PLS 138/2017, SF|PLS 249/2017, SF|PLS 293/2016, SF|PLS 298/2017, SF|PLS 314/2015, SF|PLS 423/2015, SF|PLS 484/2018, SF|PLS 485/2018, SF|PLS 486/2018, SF|PLS 487/2018, SF|PLS 488/2018, SF|PLS 489/2018, SF|PLS 490/2018, SF|PLS 491/2018, SF|PLS 499/2018, SF|PLS 500/2018, SF|PLS 501/2018, SF|PLS 650/2015, SF|PLS 677/2015, SF|PLS 68/2017, CD|PLV 19/2022, SF|REQ 113/2025, SF|REQ 465/2023, SF|REQ 592/2022, CD|RIC 1234/2025, CD|RIC 133/2025, CD|RIC 165/2025, CD|RIC 1928/2025, CD|RIC 2144/2026, CD|RIC 508/2022, CD|RIC 509/2022, CD|RIC 528/2022, CD|RIC 550/2025, CD|RIC 6334/2025, CD|RIC 8114/2025, CD|RIC 856/2021, CN|VET 14/2023, CN|VET 16/2023, CN|VET 26/2024, CN|VET 26/2026, CN|VET 32/2016, CN|VET 33/2016, CN|VET 35/2016, CN|VET 47/2022, CN|VET 7/2025

#### 3. Homônimo de domínio marítimo — trabalho de tripulantes de embarcações ou práticos portuários, não tripulação de aeronave (6)

CD|MSC 140/2017, CD|MSC 499/2018, CD|MSC 323/2023, CD|PL 5033/2025, CD|PL 877/2022, SF|PL 877/2022

#### 4. Nota biográfica — menção a piloto/horas de voo na biografia do homenageado (1)

CD|PL 2727/2015 — denomina aeroporto em homenagem a comandante falecido, "horas de voo" aparece na biografia dele, sem dispositivo operativo sobre fadiga.

#### 5. Regulamentação de profissão de pessoal não-tripulante — jornada/descanso fora do escopo de tripulação de voo (RBAC 117) (6)

CD|PL 6172/2016 e CD|PL 1158/2026 (aeroportuário), SF|PL 1483/2021 e CD|PL 1655/2021 (mergulhador), CD|PL 1929/2026 (condutor socorrista), CD|PL 2320/2023 (videomonitoramento de motorista/piloto de transporte coletivo e aplicativos).
