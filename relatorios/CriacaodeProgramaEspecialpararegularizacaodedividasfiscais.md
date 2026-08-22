# Criação de Programa Especial para regularização de dívidas fiscais

## Resumo

- **Candidatos brutos**: 1084 Câmara / 394 Senado+Congresso → 86 / 72 após `--exigir-aviacao` (158 no piloto)
- **Aprovados**: 0
- **Reprovados**: 158
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: nenhuma linha para este tema em `Monitoramento_Consolidado.xlsx` (tema novo, sem histórico prévio pra conferir recall).

## Por que 0 aprovados (não é bug — resultado verificado)

O tema, pelo radar original do SIGALEI, é bem mais estreito que as keywords sozinhas sugerem:
`(ANAC | ...) + ("PERT" | parcelamento | regularização fiscal | refinanciamento | débito fiscal) +
(aviação | companhia aérea | aéreo)` — ou seja, um programa especial de regularização de dívida
fiscal **especificamente para o setor de aviação/companhias aéreas**. As keywords do tema em
`keywords.json` cobrem só o segundo bloco (termos fiscais); o terceiro bloco (contexto de aviação)
é coberto pela flag `--exigir-aviacao`, que já veio decidida para a sessão.

O problema: `"PERT"`, `"parcelamento"`, `"refinanciamento"`, `"débito fiscal"`, `"regularização
fiscal"` são termos genéricos que aparecem em milhares de leis tributárias/orçamentárias sem
nenhuma relação com aviação (Código Tributário, reforma tributária/IBS-CBS, LDO/LOA e seus vetos,
Código Penal/Eleitoral, RETAERO/REPENEC/PROUCA em omnibus antigos, etc.). `--exigir-aviacao` só
exige que ALGUM termo da lista `TERMOS_AVIACAO` (que inclui palavras bem genéricas como `"voo"`,
`"embarque"`, `"aeroporto"`, `"piloto"`) apareça EM QUALQUER LUGAR do texto integral — sem exigir
proximidade ou relação real com o dispositivo fiscal. Como a maioria dos candidatos são leis extensas
(vetos de LDO/LOA, conversões de MPV, reforma tributária, códigos), a colisão puramente incidental é
praticamente garantida.

**Verificação de recall** (checklist HANDOFF §3-B item 6, adaptado): antes de aceitar 0/158, rodei um
script de uso único que localizou, para as 158 proposições, a distância (em caracteres) entre o termo
fiscal batido e o termo de aviação batido no texto integral cacheado. 137/158 têm distância ≥400
caracteres (claramente duas seções não relacionadas do mesmo diploma extenso). Os 18 casos com
distância <400 caracteres foram lidos manualmente um a um — nenhum tinha um dispositivo real ligando
"programa de regularização de dívida fiscal" a "aviação"; a proximidade era coincidência de texto
corrido (ver padrões abaixo). As 3 proposições sem termo de aviação achável no PDF (match só via
`ementa`/vocabulário oficial de keywords da Câmara) também foram checadas e são igualmente sem relação
(ex. `CD|PL 6226/2016`: keyword oficial "Oficial da Aeronáutica" citado como um dos vários tipos de
autoridade policial habilitada a lavrar termo circunstanciado — nada a ver com dívida fiscal).

Reprovadas todas as 158, agrupadas pelo padrão de falso-positivo:

### 1. Colisão de homônimo: `"pert"` é substring de `"pertinente"`, `"pertencente"`, `"perto"` (10)

A keyword `"PERT"` (sigla de programa fiscal) é normalizada para `"pert"` e casada por substring —
bate dentro de palavras comuns do português sem qualquer relação com programa fiscal.

`CD|PL 6592/2016, CD|MPV 759/2016, CD|PLV 12/2017, CD|MSC 369/2019, CD|MPV 1295/2025, CD|PL 945/2026,
CN|VET 23/2017, SF|REQ 293/2021, SF|PL 508/2024, CN|VET 5/2025`

### 2. Menção incidental a "aéreo/aeroporto" num diploma tributário/orçamentário extenso, sem dispositivo de regularização fiscal ligado à aviação (145)

Padrão dominante do tema: a keyword fiscal (`parcelamento`, `refinanciamento`, `débito(s) fiscal(is)`,
`regularização fiscal`) e o termo de aviação aparecem no mesmo documento, mas em seções/dispositivos
completamente independentes — nenhum programa de regularização é criado, ampliado ou aplicado ao
setor de aviação. Inclui: vetos de LDO/LOA (que citam "aeroviário"/"aeronáutica" em rubricas
orçamentárias genéricas ao lado de dezenas de outras), a reforma tributária (IBS/CBS/PLP 68,108,58 e
correlatos, que mencionam transporte aéreo apenas como um dos setores econômicos afetados por regras
gerais), Código Tributário/Penal/Eleitoral, RETAERO/REPENEC citados de passagem em omnibus antigos
(`CD|PL 2539/2015`), e RICs endereçados ao "Ministro de Portos e Aeroportos" só por ser o titular da
pasta, sobre assunto fiscal genérico não aeroviário (`CD|RIC 3430/2025`, `CD|RIC 3432/2025`,
`CD|RIC 6470/2025` — greve de auditores fiscais da Receita).

Caso mais próximo verificado a fundo: `CD|PLV 9/2023` (conversão de MPV que também alterou o Perse)
contém, no mesmo diploma, (a) zeragem de PIS/Cofins para "transporte aéreo regular de passageiros" e
(b) reabertura de um "Programa Especial de Regularização Tributária" — mas os dois são dispositivos
independentes: o programa de regularização (art. 8º) é exclusivo para Santas Casas, hospitais e
entidades beneficentes de saúde, não para o setor aéreo. Reprovado. Mesmo padrão no veto correlato
`CN|VET 11/2023`.

Caso próximo #2: `CN|VET 19/2019` — cobrança de débitos fiscais na alienação judicial de veículos/
embarcações/**aeronaves** apreendidas (ex.: tráfico) — trata de débito fiscal sobre um bem aeronáutico
específico apreendido, não de um "programa especial" para o setor. Reprovado.

`CD|PL 817/2015, CD|PL 848/2015, CD|PL 1193/2015, CD|PL 2539/2015, CD|PL 2856/2015, CD|PL 3985/2015,
CD|MPV 691/2015, CD|PLV 24/2015, CD|PL 5198/2016, CD|PL 6226/2016, CD|PLP 257/2016, CD|PLV 29/2016,
CD|RIC 1579/2016, CD|PL 6814/2017, CD|PL 7228/2017, CD|PL 7410/2017, CD|PL 9818/2018, CD|PLP 546/2018,
CD|PLV 33/2018, CD|PL 461/2019, CD|PL 2785/2019, CD|PL 4671/2019, CD|PL 4841/2019, CD|PEC 45/2019,
CD|MPV 905/2019, CD|PLV 30/2019, CD|MSC 91/2019, CD|MSC 201/2019, CD|MSC 409/2019, CD|MSC 433/2019,
CD|MSC 580/2019, CD|MSC 604/2019, CD|PL 1091/2020, CD|PL 3887/2020, CD|MSC 406/2020, CD|MSC 691/2020,
CD|PL 458/2021, CD|PL 3754/2021, CD|PL 4309/2021, CD|PL 4444/2021, CD|PL 3278/2021, CD|PLP 111/2021,
CD|PLP 112/2021, CD|PLP 208/2021, CD|MPV 1065/2021, CD|PLV 15/2021, CD|MSC 84/2021, CD|MSC 218/2021,
CD|MSC 351/2021, CD|MSC 605/2021, CD|PL 1599/2022, CD|PL 1825/2022, CD|PLP 42/2022, CD|PLV 19/2022,
CD|MSC 109/2022, CD|PLV 9/2023, CD|RIC 3013/2023, CD|MSC 323/2023, CD|PL 599/2024, CD|PL 2021/2024,
CD|PL 3382/2024, CD|PLP 58/2024, CD|PLP 68/2024, CD|PLP 108/2024, CD|RIC 3540/2024, CD|RIC 3541/2024,
CD|MSC 612/2024, CD|PL 6329/2025, CD|PLP 221/2025, CD|MPV 1309/2025, CD|RIC 3430/2025,
CD|RIC 3432/2025, CD|RIC 6470/2025, CD|MSC 1486/2025, CD|PL 1526/2026, CD|PL 1907/2026,
CD|MPV 1356/2026, CD|MPV 1380/2026, CD|RIC 493/2026, CD|MSC 93/2026, SF|PEC 46/2015, SF|PEC 67/2015,
SF|PLS 104/2015, SF|PLS 167/2015, SF|PLS 208/2015, SF|PLS 319/2015, SF|PLS 448/2015, SF|PLS 486/2015,
SF|PLS 210/2016, SF|PLS 251/2016, SF|PLS 366/2016, SF|PEC 9/2017, SF|PLS 2/2017, SF|PLS 68/2017,
SF|PLS 55/2017, SF|PLS 257/2018, SF|PLS 261/2018, SF|PLS 352/2018, SF|PLS 353/2018, SF|PLS 354/2018,
SF|PL 1542/2019, SF|PL 5134/2019, SF|PL 5462/2019, SF|PL 2816/2020, SF|PLP 101/2021, SF|PDL 1118/2021,
SF|PDL 1120/2021, SF|PDL 1119/2021, SF|PL 2991/2022, SF|REQ 592/2022, SF|PL 3113/2023, SF|REQ 31/2026,
CN|VET 1/2015, CN|VET 4/2015, CN|VET 5/2015, CN|VET 62/2015, CN|VET 64/2015, CN|VET 4/2016,
CN|VET 47/2016, CN|VET 50/2016, CN|VET 25/2017, CN|VET 31/2018, CN|VET 7/2019, CN|VET 19/2019,
CN|VET 43/2019, CN|VET 5/2020, CN|VET 59/2020, CN|VET 13/2021, CN|VET 16/2021, CN|VET 44/2021,
CN|VET 45/2021, CN|VET 67/2021, CN|VET 11/2022, CN|VET 27/2022, CN|VET 36/2022, CN|VET 45/2022,
CN|VET 47/2022, CN|VET 5/2023, CN|VET 11/2023, CN|VET 14/2023, CN|VET 1/2024, CN|VET 4/2024,
CN|VET 47/2024, CN|VET 7/2025, CN|VET 51/2025, CN|VET 8/2026, CN|VET 9/2026, CN|VET 30/2026`

### 3. Requerimento de justificativa/licença de parlamentar, sem relação temática (2)

`SF|REQ 592/2022` (licença por ausência) e `SF|REQ 293/2021` (licença para atividade política) —
já contadas no grupo 1 e 2 acima respectivamente, listadas aqui só para nota: batem por "pert"/
"refinanciamento" em texto de rotina do Senado sem qualquer relação com o mérito do tema.

## Decisão sobre ambiguidade

Nenhum caso caiu em "ambiguidade real" que justificasse decisão conservadora de aprovar por cautela
de recall — a checagem de proximidade + leitura manual dos 18 casos mais próximos não encontrou
nenhum dispositivo operativo real ligando os dois blocos temáticos (fiscal + aviação). Não escrevi
`LOOP_STOP` (não é o circuito de segurança do passo 5, piloto tem 158 linhas) nem tratei como gap
estrutural de tipo de proposição (maioria é PL/MPV/PLV/VET, não REQ/RQS/OFC/MPOR/PUB).
