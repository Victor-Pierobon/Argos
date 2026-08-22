# Fingers

## Resumo

- **Candidatos brutos**: 25 (Câmara 14 + Senado/Congresso 11, após `--exigir-aviacao`)
- **Aprovados**: 9 (36%)
- **Reprovados**: 16
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: 3 linhas em `Monitoramento_Consolidado.xlsx` para este tema.

## Observações e decisões não óbvias

1. **Colisão de homônimo (11/16 reprovados, maior bloco)**: keyword `finger` bateu no sobrenome de
   uma testemunha ("Sra. Elizabeth Finger") citada no relatório final da CPI dos Maus-tratos - 2017,
   texto anexado ao inteiro teor de uma leva de 11 PLS do Senado de 2018, todos com a mesma autoria
   ("CPI dos Maus-tratos - 2017"). Nenhum dos 11 projetos trata de aviação -- ementas cobrem
   Estatuto da Criança e do Adolescente (acesso a cinema/teatro, Conselho Tutelar, visita a presídio,
   violência doméstica) e Lei de Execução Penal. `--exigir-aviacao` não pegou porque o mesmo anexo
   extenso da CPI aparentemente também contém alguma menção de contexto de aviação incidental,
   suficiente para passar no filtro. Confirmado lendo o texto integral cacheado de 3 dos 11 (484, 485,
   491, 501/2018) -- mesmo trecho idêntico do anexo em todos.
2. **Acordos comerciais da OMC sobre aeronaves civis (2 casos, `MSC 1253/2024` e `MSC 1441/2025`)**:
   ambos citam "pontes de embarque de passageiros" apenas como um item na lista de produtos cobertos
   pelo *Agreement on Trade in Civil Aircraft* (junto com turbinas, simuladores de voo etc.) -- menção
   incidental em lista genérica de mercadorias, sem qualquer dispositivo operativo sobre pontes de
   embarque/fingers.
3. **RICs com menção de contexto, não de objeto (3 casos)**: `RIC 129/2019` cita "pontes de embarque"
   apenas ao narrar o histórico de um aeroporto (RIC é sobre concessão de aeroportos à iniciativa
   privada, tema diferente); `RIC 814/2021` e `RIC 815/2021` (texto quase idêntico) usam "ponte de
   embarque acoplada" só para descrever a circunstância física de um incidente de controle sanitário
   em voo -- não tratam de pontes de embarque como objeto.
4. **Dispositivo real embutido em lei mais ampla (2 aprovados)**: `PL 2881/2026` altera o Estatuto da
   Pessoa Idosa e, no §5º, dá prioridade explícita ao uso de ponte de embarque para idosos quando
   disponível, além de determinar a regulamentação de protocolos pela ANAC -- aprovado mesmo o projeto
   sendo majoritariamente sobre outro assunto (assistência a idosos em geral). `PL 3703/2026` altera a
   Lei 11.182/2005 para incluir "disponibilização de ponte de embarque" como um dos indicadores de
   desempenho operacional que a ANAC deve regular/fiscalizar/sancionar em aeroportos concedidos --
   dispositivo real, não menção passageira.
5. **Match só encontrado com normalização de espaço (`PL 339/2025`)**: a keyword "pontes de embarque"
   não bate por substring exato no texto extraído do PDF porque o `pypdf` insere quebras de
   linha/espaços extras entre as palavras ("pontes  de  embarque," com espaço duplo e quebra); o match
   real do pipeline usa normalização de espaço em branco. Conferido manualmente: o projeto estabelece
   prioridade real de pontes de embarque para alocação a passageiros com necessidade de assistência
   especial -- aprovado.
6. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 25 linhas, bem abaixo do teto de 1000).

## Aprovados (9)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|PL 5586/2019 | Define "finger" no próprio texto; obriga disponibilização de ambulift quando o portão não tem finger, para acessibilidade de PCD. |
| CD|PL 5341/2023 | Obriga rampas de acesso/pontes de embarque como equipamento de embarque e desembarque -- objeto central do tema. |
| CD|PL 339/2025 | Dá prioridade de alocação de pontes de embarque a passageiros com necessidade de assistência especial (PNAE). |
| CD|PL 1883/2025 | Obriga plataformas de acessibilidade/fingers móveis em aeroportos sem rampa ou ponte de acesso -- objeto central do tema. |
| CD|PL 5223/2025 | Obriga pontes de embarque e desembarque (fingers) em aeroportos de capitais com voos regulares -- objeto central do tema. |
| CD|PL 2776/2026 | Obriga rampas de acesso móveis quando não houver pontes de embarque (fingers) -- objeto central do tema. |
| CD|PL 2881/2026 | Estatuto da Pessoa Idosa: prioridade de uso de ponte de embarque/elevador para idosos, com regulamentação pela ANAC. |
| CD|PL 2918/2026 | Obriga equipamentos acessíveis para embarque/desembarque remoto fora dos fingers/pontes de embarque -- objeto central do tema. |
| CD|PL 3703/2026 | Inclui disponibilização de ponte de embarque como indicador de desempenho operacional regulado/sancionado pela ANAC. |

## Reprovados (16), agrupados por padrão

**Colisão de homônimo -- sobrenome "Finger" em anexo de CPI (11)** -- keyword "finger" bate no
sobrenome de uma testemunha ("Sra. Elizabeth Finger") citada no relatório da CPI dos Maus-tratos - 2017,
anexado ao texto integral de todos os 11 projetos (mesma autoria); nenhum trata de aviação:
SF|PLS 484/2018, SF|PLS 485/2018, SF|PLS 486/2018, SF|PLS 487/2018, SF|PLS 488/2018, SF|PLS 489/2018,
SF|PLS 490/2018, SF|PLS 491/2018, SF|PLS 499/2018, SF|PLS 500/2018, SF|PLS 501/2018.

**Menção incidental em lista de produtos de acordo comercial da OMC (2)** -- "pontes de embarque de
passageiros" citada apenas como item de uma lista de mercadorias cobertas pelo Acordo sobre Comércio de
Aeronaves Civis, sem dispositivo operativo sobre o tema:
CD|MSC 1253/2024, CD|MSC 1441/2025.

**Menção incidental de contexto/circunstância em RIC (3)** -- "ponte(s) de embarque" citada só para
narrar histórico de aeroporto ou descrever a circunstância física de um incidente relatado, sem o
projeto tratar de pontes de embarque como objeto:
CD|RIC 129/2019, CD|RIC 814/2021, CD|RIC 815/2021.
