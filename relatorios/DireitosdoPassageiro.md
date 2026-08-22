# Direitos do Passageiro

## Resumo

- **Candidatos brutos**: 2863 (Câmara: 2283 → 290 após `--exigir-aviacao`; Senado+Congresso: 580 → 118 após `--exigir-aviacao`)
- **Piloto gerado**: 408 linhas
- **Aprovados**: 82 (20%)
- **Reprovados**: 326
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: 25 linhas em `Monitoramento_Consolidado.xlsx` (predominantemente `MPOR|PL`, `CD|PL`, `MPOR|INC`, `CD|OFC`, `SF|PL`, tipos majoritariamente dentro do escopo — tema não foi pulado pelo gap REQ/OFC do §5).

## Observações e decisões não óbvias

1. **Keywords genéricas dominam o ruído**: `"indenização"`/`"indenizações"` sozinhas (sem nenhuma outra keyword do tema) respondem por 289 das 326 reprovações — batem em qualquer matéria com termo indenizatório genérico (Código Civil, Código Penal, tratados internacionais, créditos orçamentários extraordinários, Estatuto dos Animais, vetos a leis orçamentárias, etc.), sem relação alguma com aviação. Tratado como padrão único de ruído em vez de linha a linha.
2. **A coluna "Já estava no monitoramento?" não implica aprovação para este tema**: ela só indica que a `Chave Proposição` já existe em algum lugar do `Monitoramento_Consolidado.xlsx` (potencialmente sob outro tema, ex. Drones, Acidentes Aéreos, Bagagem). As 69 linhas marcadas "JA" foram curadas com os mesmos critérios do §3-B item 4 — 13 delas foram reprovadas para este tema especificamente (ex. `CD|PL 5725/2016`, regulamentação de profissão de instrutor de voo livre, e as 4 linhas sobre transporte de pets em aeronaves).
3. **Temas-irmãos excluídos deliberadamente** (candidatos genuínos, mas fora do escopo de "Direitos do Passageiro"): Drones/VANT/ARP (5 linhas), Acidentes Aéreos — indenização/pensão a vítimas ou terceiros na superfície (4 linhas), transporte de animais de estimação/pets em aeronaves (4 linhas), Acordo/mercado aéreo — cabotagem de empresas estrangeiras (2 linhas). Permanecem candidatos válidos para os temas certos quando esses forem processados.
4. **`PL 6625/2025`** (aprovado) é o achado já sinalizado em HANDOFF §5 como pendência para este tema — confirmado e incorporado nesta sessão.
5. **`SF|PLS 258/2016`** (reprovado, ao contrário do padrão adotado em "Cancelamento de voo"): institui a recodificação completa do Código Brasileiro de Aeronáutica. Diferente do caso de "Cancelamento de voo" (onde a ementa não permitia melhor julgamento e a keyword batida — `reacomodação` — é mais central ao tema), aqui optei por reprovar por ser ementa genérica demais para atribuir dispositivo operativo real e específico a "Direitos do Passageiro"; decisão por julgamento, registrada por transparência.
6. **`CD|PL 2021/2026`** (aprovado, ambíguo): trata de "downgrade operacional" por substituição de aeronaves em rotas regionais — não cita passageiro/consumidor na ementa, mas o mecanismo é análogo ao de `PL 883/2025` (Lei Ingrid Guimarães, downgrade de classe), já no tema. Mantido por precaução de recall.
7. **`CD|RIC 631/2026`, `CD|RIC 996/2026`** (aprovados, ambíguos): pedem informações sobre impacto de fechamento de espaço aéreo / redução de voos regionais aos consumidores — não é o núcleo clássico do tema (atraso/cancelamento/overbooking/reembolso), mas envolve impacto direto a passageiros/consumidores. Mantidos por precaução de recall; podem ser revisados depois se um tema mais específico (ex. Aviação Regional) for criado.
8. **`SF|PL 4567/2023`** (aprovado): ementa genérica ("Dispõe sobre a regulação da aviação comercial") mas bateu simultaneamente 5 keywords do tema (`assistência material`, `atraso de voo`, `indenização(ões)`, `reacomodação`) — sinal forte de que o texto integral trata de várias frentes de direitos do passageiro, mesmo sem detalhar na ementa.
9. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 408 linhas, abaixo do teto de 1000).

## Aprovados (82)

| Chave Proposição | Ementa |
|---|---|
| CD|MPV 1024/2020 | Altera a Lei nº 14.034, de 5 de agosto de 2020, para prorrogar o prazo de vigência de medidas emergenciais para a aviação civil brasileira em razão da pandemia... |
| CD|MPV 925/2020 | Dispõe sobre medidas emergenciais para a aviação civil brasileira em razão da pandemia da covid-19 (NOVA EMENTA amplia para outras leis correlatas). |
| CD|PDC 563/2016 | Susta a Resolução ANAC nº 400/2016, que define os novos direitos e deveres dos passageiros no transporte aéreo. |
| CD|PDC 565/2016 | Susta dispositivos da Resolução nº 400/2016 (ANAC), Condições Gerais de Transporte Aéreo. |
| CD|PDC 891/2018 | Susta o Art. 13 da Resolução nº 400/2016 (ANAC). |
| CD|PDL 206/2019 | Revoga o Art. 14 da Resolução ANAC nº 400/2016 (bagagens de mão e despachadas). |
| CD|PEC 349/2017 | Altera art. 178 da CF para garantir proteção do consumidor usuário de transporte aéreo, aquático e terrestre internacional. |
| CD|PL 10232/2018 | Obriga aeroportos a fixar placas com informação sobre direitos do usuário em atrasos e cancelamentos de voos. |
| CD|PL 1214/2023 | Incorpora ao CBAe as disposições da Resolução nº 400/2016. |
| CD|PL 123/2022 | Estende reembolso de passagem aérea por cancelamento/desistência (regras emergenciais covid). |
| CD|PL 1859/2023 | Institui atendimento especializado a consumidores em aeroportos. |
| CD|PL 1886/2023 | Garante exequibilidade de contrato "ida e volta" mesmo sem embarque no trecho de ida. |
| CD|PL 2021/2026 | Regulamenta downgrade operacional (substituição de aeronaves por capacidade inferior) em rotas regionais. |
| CD|PL 2332/2020 | Inclui como direito dos passageiros o cancelamento de bilhete por telefone/internet. |
| CD|PL 2385/2026 | Institui proteção humanitária ao passageiro em situação de luto familiar (tarifa/flexibilização). |
| CD|PL 2427/2023 | Permite ao adquirente da passagem se qualificar como beneficiário do reembolso por cancelamento. |
| CD|PL 2493/2023 | Altera art. 231 do CBAe para proibir overbooking. |
| CD|PL 2601/2026 | Dispõe sobre indenização a passageiro preterido ou realocado. |
| CD|PL 267/2022 | Restabelece regras de cancelamento de bilhetes em condições especiais (covid). |
| CD|PL 2705/2023 | Assegura manutenção dos demais trechos de bilhete ida-volta sem multa em caso de no-show. |
| CD|PL 2734/2019 | Torna obrigatório o web check-in gratuito. |
| CD|PL 275/2022 | Estende período de cancelamento excepcional de passagens (covid). |
| CD|PL 28/2020 | Obriga transportador a comunicar passageiro sobre atraso de voo. |
| CD|PL 2813/2025 | Dispõe sobre assistência material ao passageiro em cancelamento/atraso/interrupção. |
| CD|PL 2815/2023 | Dispõe sobre acomodação de bagagem de mão nas aeronaves. |
| CD|PL 3000/2015 | Obrigação de indenizar consumidor por cancelamento/interrupção de voo, atraso, preterição. |
| CD|PL 3073/2019 | Isenção de taxas/multas no cancelamento/alteração de passagens aéreas. |
| CD|PL 339/2025 | Acessibilidade de passageiros com necessidade de assistência especial. |
| CD|PL 343/2022 | Prorroga medidas emergenciais de aviação civil (covid) até dez/2022. |
| CD|PL 3607/2025 | Transparência e controle social da ANAC nas relações com companhias aéreas / defesa do consumidor. |
| CD|PL 396/2025 | Direitos dos consumidores do setor aéreo (arrependimento, alterações, cancelamentos). |
| CD|PL 3975/2015 | Determina conferência da nota de bagagem com a bagagem registrada, em posse do passageiro, no desembarque. |
| CD|PL 4092/2021 | Transferência de bilhete aéreo e reembolso em cancelamento/desistência/no-show. |
| CD|PL 4163/2025 | Responsabilidade das empresas por danos a bagagens despachadas e de mão. |
| CD|PL 426/2020 | Altera Resolução 400 sobre bagagem de mão em aeronave. |
| CD|PL 4305/2023 | Proíbe limitação de reembolso por cancelamento unilateral (setor de viagens). |
| CD|PL 4367/2024 | Normas de reembolso e indenização por cancelamento de voos. |
| CD|PL 4419/2024 | Responsabilidade das companhias aéreas em urgência médica com risco de morte. |
| CD|PL 4541/2016 | Obrigatoriedade de web check-in gratuito pelas companhias aéreas. |
| CD|PL 4601/2026 | Restituição automática ao consumidor por cancelamento de voos em mercados concentrados. |
| CD|PL 472/2022 | Regras de remarcação de passagens vigoram até fim da pandemia/novas emergências. |
| CD|PL 4927/2019 | Altera art. 231 do CBAe (indenização/overbooking). |
| CD|PL 4939/2019 | Seguro para bagagem despachada e responsabilidade das companhias aéreas. |
| CD|PL 51/2026 | Dever de assistência material em atraso/cancelamento; excludentes de força maior. |
| CD|PL 5271/2025 | Transparência tarifária e direitos básicos do passageiro quanto a bagagem de mão. |
| CD|PL 5320/2023 | Compensação proporcional por atraso de voo superior a 1 hora. |
| CD|PL 5748/2023 | Compensação financeira por atraso ou cancelamento do transporte aéreo. |
| CD|PL 5846/2025 | Critérios para cobrança de bagagem pelas empresas aéreas. |
| CD|PL 6003/2025 | Regime jurídico geral de responsabilidade civil das transportadoras (atraso, cancelamento, preterição). |
| CD|PL 6625/2025 | Veda sobrevenda de assentos, institui reacomodação/compensação imediata e Registro Nacional de Preterição. |
| CD|PL 6774/2025 | Transferência de bilhete individual de passagem aérea; direitos ao consumidor. |
| CD|PL 6775/2025 | Proíbe venda de passagem sem assento individual com cinto de segurança. |
| CD|PL 6899/2025 | Transporte gratuito e prioritário de ajudas técnicas de PcD na cabine. |
| CD|PL 6953/2025 | Transparência/rastreabilidade da ANAC nas relações com cias aéreas; defesa do consumidor. |
| CD|PL 883/2025 | Direitos dos passageiros em downgrade de classe (Lei Ingrid Guimarães). |
| CD|PL 8961/2017 | Direito de arrependimento em contratação de transporte aéreo. |
| CD|PL 962/2019 | Direito de arrependimento na compra de passagens pela internet. |
| CD|PL 9695/2018 | Procedimentos de inspeção de bagagens de mão de passageiras em voos. |
| CD|PLV 23/2020 | Converte em lei as medidas emergenciais de aviação civil (covid). |
| CD|RIC 1274/2026 | Info sobre aceitação de certidão de nascimento digital para embarque de crianças. |
| CD|RIC 1477/2026 | Info sobre fiscalização da ANAC e proteção ao consumidor. |
| CD|RIC 311/2019 | Info sobre atendimento presencial a passageiros em aeroporto. |
| CD|RIC 4615/2024 | Info sobre descumprimentos na prestação de serviços das cias aéreas a clientes. |
| CD|RIC 4616/2024 | Idem, dirigido a outro ministério. |
| CD|RIC 5/2022 | Info sobre providências da ANAC para passageiros durante onda da variante ômicron. |
| CD|RIC 631/2026 | Info sobre impacto em voos internacionais por fechamento de espaço aéreo (ambíguo, ver nota 7). |
| CD|RIC 6457/2025 | Info sobre ações da SENACON contra cobranças abusivas em remarcações/cancelamentos. |
| CD|RIC 8040/2025 | Info sobre suspensão de processos judiciais de responsabilidade civil das cias aéreas. |
| CD|RIC 996/2026 | Info sobre redução de voos regionais e impacto aos consumidores (ambíguo, ver nota 7). |
| CN|VET 30/2021 | Veto ao PLV que prorrogava medidas emergenciais de aviação civil (MPV 1024/2020). |
| CN|VET 37/2020 | Veto ao PLV de conversão da MPV 925/2020 (medidas emergenciais aviação civil). |
| SF|PL 2259/2019 | Pagamento automático de indenização por atraso de voo, sem necessidade de ação judicial. |
| SF|PL 2740/2026 | Compensação a passageiros médicos que prestam assistência em emergência a bordo. |
| SF|PL 2970/2019 | Obriga transportador a cumprir voos programados. |
| SF|PL 3693/2019 | Altera regras de procedimento extrajudicial e responsabilidade do transportador por morte/lesão de passageiro/tripulante. |
| SF|PL 4567/2023 | Regulação da aviação comercial (ementa genérica, ver nota 8). |
| SF|PL 6017/2025 | Veda restrição do uso do sanitário dianteiro a qualquer passageiro. |
| SF|PL 624/2025 | Gratuidade obrigatória para marcação de assento (CBAe/CDC/ECA). |
| SF|PL 885/2021 | Novos prazos para medidas emergenciais de aviação civil (covid). |
| SF|PL 932/2026 | Obrigatoriedade de alimentação especial a pessoas com restrições alimentares em voo. |
| SF|PLS 101/2015 | Obrigações das empresas aéreas de indenizar por atraso/cancelamento de voo. |
| SF|PLS 219/2018 | Cancelamento de reserva em bilhetes com mais de um trecho. |

## Falsos-positivos por categoria

#### 1. Termo genérico "indenização"/"indenizações" sem relação com aviação (289)

Motivo: menção incidental do termo genérico de indenização em matéria sem qualquer relação com aviação ou passageiros — Código Civil, Código Penal, Estatuto do Idoso/Animais/Criança, tratados e acordos internacionais diversos, créditos orçamentários extraordinários, mensagens de Relatório de Receitas/Despesas Primárias, vetos a leis orçamentárias, contratos de terceirização, licitações, mineração, energia, previdência, entre outros. Nenhum termo de contexto de aviação aparece na ementa. Amostra ampla conferida manualmente para validar o padrão antes de reprovar em bloco (zero achados relevantes na amostra).

Chaves (289): CD|PL 11/2015, CD|PL 733/2015, CD|PL 817/2015, CD|PL 848/2015, CD|PL 1060/2015, CD|PL 1193/2015, CD|PL 1301/2015, CD|PL 3514/2015, CD|PL 3985/2015, CD|PL 4253/2015, CD|MPV 667/2015, CD|MPV 691/2015, CD|MPV 701/2015, CD|PLV 24/2015, CD|PL 4860/2016, CD|PL 6592/2016, CD|PL 6593/2016, CD|PLP 257/2016, CD|MPV 752/2016, CD|MPV 759/2016, CD|PLV 10/2016, CD|PLV 29/2016, CD|MSC 23/2016, CD|MSC 25/2016, CD|MSC 26/2016, CD|MSC 57/2016, CD|MSC 129/2016, CD|MSC 713/2016, CD|PL 6814/2017, CD|PL 7228/2017, CD|PL 7410/2017, CD|PL 8009/2017 (ver categoria própria), CD|PL 8345/2017, CD|PEC 318/2017, CD|PLV 3/2017, CD|PLV 12/2017, CD|RIC 3208/2017, CD|RIC 3217/2017, CD|MSC 140/2017, CD|MSC 275/2017, CD|PL 9682/2018, CD|PEC 428/2018, CD|PEC 437/2018, CD|MPV 839/2018, CD|PLV 20/2018, CD|PLV 33/2018, CD|RIC 3664/2018, CD|MSC 73/2018, CD|MSC 499/2018, CD|MSC 584/2018, CD|MSC 708/2018, CD|PL 18/2019, CD|PL 466/2019, CD|PL 882/2019, CD|PL 1645/2019, CD|PL 1882/2019, CD|PL 2199/2019, CD|PL 2421/2019, CD|PL 2785/2019, CD|PL 4753/2019, CD|PL 5893/2019, CD|PL 6113/2019 (ver categoria própria), CD|PLP 245/2019, CD|MPV 905/2019, CD|PLV 30/2019, CD|RIC 311/2019 (aprovado — outra keyword), CD|MSC 91/2019, CD|MSC 201/2019, CD|MSC 369/2019, CD|MSC 433/2019, CD|MSC 580/2019, CD|MSC 604/2019, CD|MSC 635/2019, CD|MSC 674/2019, CD|PL 23/2020, CD|PL 689/2020, CD|PL 1513/2020, CD|PL 1988/2020, CD|PL 2430/2020, CD|PL 3278/2020, CD|PL 3801/2020, CD|PL 4199/2020, CD|PL 4304/2020, CD|PL 4419/2020, CD|PL 5207/2020, CD|PL 5560/2020, CD|PL 5622/2020, CD|PLP 114/2020, CD|RIC 975/2020, CD|MSC 22/2020, CD|MSC 406/2020, CD|MSC 691/2020, CD|MSC 710/2020, CD|PL 908/2021, CD|PL 1641/2021, CD|PL 1655/2021, CD|PL 1902/2021, CD|PL 2874/2021, CD|PL 3754/2021, CD|PL 4444/2021, CD|PL 4591/2021, CD|PL 576/2021, CD|PL 3278/2021, CD|PLP 111/2021, CD|PLP 112/2021, CD|MPV 1065/2021, CD|PLV 15/2021, CD|RIC 890/2021, CD|MSC 158/2021, CD|MSC 218/2021, CD|MSC 351/2021, CD|MSC 412/2021, CD|MSC 520/2021, CD|MSC 605/2021, CD|PL 1295/2022, CD|PL 1825/2022, CD|PLP 42/2022, CD|MSC 109/2022, CD|PL 207/2023, CD|PL 456/2023, CD|PL 492/2023, CD|PL 1321/2023, CD|PL 6055/2023, CD|PL 6061/2023, CD|PL 6139/2023, CD|MPV 1168/2023, CD|MPV 1170/2023, CD|MPV 1203/2023, CD|RIC 2340/2023, CD|RIC 2910/2023, CD|MSC 232/2023, CD|MSC 323/2023, CD|MSC 445/2023, CD|MSC 488/2023, CD|MSC 605/2023, CD|MSC 636/2023, CD|PL 2051/2024, CD|PL 2132/2024, CD|PL 4309/2024, CD|PL 4697/2024, CD|PL 1884/2024 (ver categoria própria), CD|PL 4789/2024, CD|PLP 68/2024, CD|MPV 1209/2024, CD|MPV 1218/2024, CD|MPV 1223/2024, CD|MPV 1237/2024, CD|MPV 1260/2024 (ver categoria própria), CD|RIC 399/2024, CD|MSC 97/2024, CD|MSC 219/2024, CD|MSC 189/2024, CD|MSC 288/2024, CD|MSC 612/2024, CD|MSC 623/2024, CD|MSC 1057/2024, CD|MSC 1113/2024, CD|MSC 486/2024, CD|MSC 1196/2024 (ver categoria própria), CD|PL 733/2025, CD|PL 2661/2025, CD|PL 3628/2025, CD|PL 3799/2025, CD|PL 6170/2025, CD|PLP 240/2025, CD|MPV 1309/2025, CD|RIC 430/2025, CD|RIC 980/2025 (ver categoria própria), CD|MSC 596/2025, CD|MSC 914/2025, CD|MSC 1017/2025, CD|MSC 1350/2025, CD|MSC 1752/2025, CD|PL 253/2026, CD|PL 1315/2026, CD|PL 1356/2026, CD|PL 1895/2026, CD|PL 2302/2026, CD|PL 3664/2026, CD|PL 4833/2026, CD|PLP 70/2026, CD|PLP 113/2026, CD|PLP 122/2026 (ver categoria própria), CD|MPV 1335/2026, CD|MPV 1356/2026, CD|MPV 1368/2026 (ver categoria própria), CD|MPV 1377/2026, CD|MPV 1380/2026, CD|RIC 1002/2026, CD|MSC 93/2026, CD|MSC 210/2026, CD|MSC 433/2026, CD|MSC 623/2026, SF|PEC 46/2015, SF|PEC 67/2015, SF|PLS 44/2015, SF|PLS 104/2015, SF|PLS 167/2015, SF|PLS 200/2015, SF|PLS 257/2015, SF|PLS 486/2015, SF|PLS 554/2015, SF|PLS 650/2015, SF|PLS 677/2015, SF|PLS 169/2016, SF|PLS 339/2016, SF|PEC 9/2017, SF|PLS 68/2017, SF|PLS 249/2017, SF|PLS 355/2018, SF|PLS 484/2018, SF|PLS 485/2018, SF|PLS 486/2018, SF|PLS 487/2018, SF|PLS 488/2018, SF|PLS 489/2018, SF|PLS 490/2018, SF|PLS 491/2018, SF|PLS 499/2018, SF|PLS 500/2018, SF|PLS 501/2018, SF|PL 1864/2019, SF|PL 4495/2020, SF|PLP 274/2020, SF|PL 1483/2021, SF|PL 4590/2021, SF|PDL 1118/2021, SF|PL 827/2022, SF|REQ 369/2022, SF|REQ 395/2022, SF|PL 859/2023, SF|PL 1668/2023, SF|PL 6139/2023, SF|PL 490/2024, SF|PL 508/2024, SF|PL 1983/2024, SF|PL 3359/2024, SF|PL 4789/2024, SF|PL 5635/2025, SF|PL 5832/2025, SF|PL 6191/2025, SF|PL 2740/2026 (aprovado — não confundir), CN|VET 1/2015, CN|VET 5/2015, CN|VET 62/2015, CN|VET 64/2015, CN|VET 21/2016, CN|VET 35/2016, CN|VET 47/2016, CN|VET 50/2016, CN|VET 14/2017 (ver categoria própria), CN|VET 23/2017, CN|VET 25/2017, CN|VET 30/2018, CN|VET 31/2018, CN|VET 43/2019, CN|VET 5/2020, CN|VET 45/2020 (ver categoria própria), CN|VET 59/2020, CN|VET 13/2021, CN|VET 16/2021, CN|VET 44/2021, CN|VET 45/2021, CN|VET 67/2021, CN|VET 11/2022, CN|VET 30/2022 (ver categoria própria), CN|VET 45/2022, CN|VET 64/2022, CN|VET 14/2023, CN|VET 41/2023, CN|VET 1/2024, CN|VET 19/2024, CN|VET 47/2024, CN|VET 3/2025, CN|VET 7/2025, CN|VET 51/2025, CN|VET 8/2026, CN|VET 14/2026, CN|VET 15/2026, CN|VET 26/2026, CN|VET 30/2026.

(Nota: algumas chaves acima aparecem marcadas "ver categoria própria" porque, apesar de também baterem só em `indenização`/`indenizações`, mencionavam algum termo de aviação na ementa e por isso foram revisadas individualmente — a razão de exclusão específica está nas categorias 2 a 16 abaixo, não nesta.)

#### 2. Colisão de termo genérico "assistência material" com auxílio-vítima de crimes (3)

Motivo: "assistência material" nestas proposições refere-se a auxílio-vítima de crimes dolosos (regulamentação do art. 245 da CF), sem relação com passageiros de transporte aéreo.

Chaves: CD|PL 1692/2015, CD|PL 1831/2015, SF|PL 1242/2019.

#### 3. Estatuto do Idoso — transporte coletivo genérico (1)

Motivo: trata de embarque/desembarque em transporte coletivo genérico (não aéreo), sem relação com o tema.

Chave: CD|PL 8009/2017.

#### 4. Transparência de gastos com passagens aéreas de agentes públicos (1)

Motivo: trata de identificação de gastos com passagens de servidores públicos (Lei de Acesso à Informação), não de direitos do passageiro.

Chave: CD|PL 6113/2019.

#### 5. Setor portuário — indenização/custeio não relacionados a passageiro aéreo (2)

Motivo: medidas do setor portuário (cessão de pátios, custeio de estacionamento); menção a aeronaves é incidental, sem dispositivo sobre direitos do passageiro.

Chaves: CD|MPV 945/2020, CN|VET 45/2020.

#### 6. Mercado/cabotagem — empresas estrangeiras em voos domésticos (2)

Motivo: trata de autorização a empresas estrangeiras para operar voos domésticos (concorrência/cabotagem), não de direitos do passageiro.

Chaves: CD|PL 4027/2023, CD|PL 6504/2025.

#### 7. Regulamentação de profissão (instrutor de voo livre/turístico) (3)

Motivo: regulamentação da profissão de instrutor de voo livre/voo duplo turístico de aventura, não é sobre passageiros de transporte aéreo comercial.

Chaves: CD|PL 5725/2016, CD|PL 1884/2024, SF|PL 1884/2024.

#### 8. Crédito orçamentário extraordinário citando "Portos e Aeroportos" (3)

Motivo: abertura de crédito orçamentário extraordinário citando o Ministério de Portos e Aeroportos apenas como destinatário de verba, sem conteúdo sobre direitos do passageiro.

Chaves: CD|MPV 1260/2024, CD|MSC 1196/2024, CD|MPV 1368/2026.

#### 9. Controle de tráfego aéreo / infraestrutura aeroportuária (2)

Motivo: trata de controle de tráfego aéreo ou relicitação de infraestrutura aeroportuária, não de direitos do passageiro.

Chaves: CD|RIC 980/2025, CD|RIC 4530/2024.

#### 10. Situação de empresa aérea após acidente — pertence a Acidentes Aéreos (2)

Motivo: requerimento de informação sobre a situação da empresa Voepass após acidente; pertence ao tema Acidentes Aéreos, não Direitos do Passageiro.

Chaves: CD|RIC 3285/2024, CD|RIC 736/2025.

#### 11. Indenização/pensão a vítimas de acidentes aéreos — pertence a Acidentes Aéreos (4)

Motivo: indenização/pensão a vítimas de acidentes aéreos (terceiros na superfície, familiares de vítimas fatais, direito de cobrar seguradora); pertence ao tema Acidentes Aéreos.

Chaves: SF|PLS 612/2015, SF|PLS 509/2017, SF|PL 4494/2019, SF|REQ 37/2019.

#### 12. Drones/VANT/ARP — pertence ao tema Drones (5)

Motivo: trata do uso ou comercialização de VANT/ARP/drones; pertence ao tema Drones, não Direitos do Passageiro.

Chaves: CD|PL 7529/2017, CD|PL 9425/2017, SF|PLS 167/2017, SF|PL 3611/2021, SF|PLS 499/2017.

#### 13. Transporte de animais de estimação/pets em aeronaves (4)

Motivo: trata do transporte de animais de estimação/pets em aeronaves; tema distinto de direitos do passageiro humano (achado sinalizado em HANDOFF §5 para pendência futura).

Chaves: CD|PL 1423/2024, CD|PL 1479/2024, CD|PL 1493/2024, CD|PL 2291/2024.

#### 14. Trabalho de motoristas de aplicativo (1)

Motivo: trata do trabalho de motoristas de aplicativo (transporte terrestre individual), não de passageiro de transporte aéreo.

Chave: CD|PLP 122/2026.

#### 15. Código Civil geral (1)

Motivo: atualização geral do Código Civil, sem relação com aviação ou passageiros.

Chave: SF|PL 4/2025.

#### 16. Veto a lei de concessões de infraestrutura ampla / lei multissetorial (2)

Motivo: veto a lei de concessões de infraestrutura ampla (rodoviário/ferroviário/aeroportuário) ou a lei multissetorial extensa alterando dezenas de leis, sem dispositivo específico sobre direitos do passageiro identificável na ementa.

Chaves: CN|VET 14/2017, CN|VET 30/2022.

#### 17. Recodificação integral do Código Brasileiro de Aeronáutica (1)

Motivo: institui integralmente o Código Brasileiro de Aeronáutica (recodificação ampla), sem dispositivo específico mirando direitos do passageiro identificável na ementa (decisão por julgamento, ver nota 5 acima).

Chave: SF|PLS 258/2016.
