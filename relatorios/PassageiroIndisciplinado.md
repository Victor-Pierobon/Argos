# Relatório de curadoria — Passageiro indisciplinado

- **Flag usada**: `--exigir-aviacao`
- **Candidatos brutos**: Câmara 217 | Senado+Congresso 53
- **Após filtro de contexto de aviação**: Câmara 27 | Senado+Congresso 9 (piloto: 36 linhas)
- **Aprovados**: 5
- **Reprovados**: 31

## Critério

Aprovado: dispositivo operativo real mirando o objeto do tema (regulação/tipificação de
indisciplina/perturbação a bordo, proibição de embarque por risco à segurança), mesmo quando
embutido em lei mais ampla; requerimento de informação inteiramente sobre um caso concreto de
remoção/expulsão de passageiro de aeronave. Reprovado: menção incidental fora do contexto de
aviação, ou mesma palavra/frase usada em outro tipo de transporte/procedimento administrativo
sem relação com indisciplina de passageiro em voo.

## Reprovados, por padrão

**Falso positivo da keyword "expulsão/expulsões" (27 linhas)** — o termo bate em contextos
totalmente alheios ao tema: deportação/migração de estrangeiros (`CD|PL 2516/2015`,
`CD|PL 305/2020`, `CD|PL 719/2022`, `CD|PL 1009/2025`, `CN|VET 12/2017`, `SF|PDL 306/2021`,
`SF|PDL 344/2021`, `CD|PDL 377/2021`, `CD|PDL 77/2022`, `CD|RIC 636/2021`), direito penal/segurança
pública sem foco em aviação (`CD|PL 6592/2016`, `CD|PLP 111/2021`, `CD|PLP 112/2021`,
`CD|PL 4433/2023`, `CD|PL 5556/2025`, `CD|PL 3571/2026`, `SF|PEC 131/2015`), pensão militar
(`CD|PL 4336/2024`), homenagem histórica a João Cândido (`CD|PL 6875/2017`, `CD|PL 1744/2019`),
remoção de comunidade quilombola (`CD|RIC 335/2020`), decisão do STF não relacionada
(`CD|PDL 1126/2021`), convenção marítima da IMO (`CD|MSC 448/2023`), saúde/agrotóxicos
(`CD|PL 4636/2024`), bioma Cerrado (`SF|PL 5462/2019`), assistência a filho com deficiência
(`SF|PEC 67/2015`) e licenciamento de drones (`CD|PL 16/2015`, onde "expulsão" nem é o foco do
texto).

**Falso positivo das keywords "comportamento inadequado"/"proibição de embarque" (4 linhas)** —
mesma frase usada em outro tipo de transporte ou procedimento administrativo, não indisciplina de
passageiro em aeronave: `CD|PL 4631/2016` (monitor em transporte escolar terrestre),
`CD|PL 8009/2017` (negligência de motorista com idoso em embarque/desembarque de ônibus/veículo de
transporte coletivo terrestre — conferido no texto integral, é sobre Estatuto do Idoso, não
aviação), `CD|PL 752/2020` (fiscalização sanitária Covid-19 em transporte interestadual terrestre,
"proibição de embarque" por sintoma de doença), `CD|PL 3603/2025` (proibição judicial de embarque
em voos/cruzeiros como mecanismo de cobrança de dívida alimentar, tema é execução de pensão
alimentícia, não indisciplina de passageiro).

## Aprovados

`CD|PL 6365/2019`: altera o Código Brasileiro de Aeronáutica para tipificar o crime de
perturbação a bordo de aeronaves — núcleo do tema.

`SF|PL 361/2023`: altera o Código Penal e a Lei de Contravenções Penais para tipificar lesão
corporal e ameaça a bordo de aeronave e incluir "promoção de tumulto ou perturbação a bordo de
aeronave" no rol de contravenções contra a paz pública — núcleo do tema.

`SF|PL 1524/2025`: institui a Lista Nacional de Proibição de Embarque Aéreo por Risco à
Segurança Pública e à Integridade dos Passageiros (LNPE) — núcleo do tema.

`CN|VET 30/2022`: veto parcial ao PLV 5/2022 (oriundo da MPV 1089/2021), que altera o art. 232
do Código Brasileiro de Aeronáutica — dispositivo operativo real sobre regulamentação do
tratamento a ser dado ao "passageiro indisciplinado" e possibilidade de bloqueio de venda de
bilhete por até 12 meses a passageiro que praticou ato de indisciplina gravíssimo (conferido no
texto integral) — aprovado por "dispositivo operativo real embutido em lei mais ampla" (critério
HANDOFF §3-B item 4), mesmo o PL principal sendo sobre transporte aéreo em geral.

`CD|RIC 699/2021`: requerimento de informação à ANAC inteiramente sobre um caso concreto de
expulsão de crianças autistas de aviões por não uso de máscara — requerimento de informação
inteiramente sobre o tema.

## Gap conhecido (HANDOFF §5)

Nenhum gap novo identificado. Volume final baixo (5 de 36) é coerente com o padrão já visto em
outros temas: a maior parte do ruído vem de keywords genéricas ("expulsão", "comportamento
inadequado", "proibição de embarque") capturando contextos totalmente fora de aviação civil.
