# Contratação de seguro viagem INTERNACIONAL

## Resumo

- **Candidatos brutos**: 158 (Câmara 9 + Senado/Congresso 149, após `--exigir-aviacao`)
- **Aprovados**: 1 (0,6%)
- **Reprovados**: 157
- **Filtro usado**: `--exigir-aviacao`
- **Keywords**: `seguro viagem`, `seguro-viagem`, `seguro viagem internacional`, `seguro de passageiro`,
  `seguros de passageiro` (só as duas primeiras geraram matches reais).

## Observações e decisões não óbvias

1. **Achado principal: 149 dos 158 candidatos (94%) são ruído de um único padrão de boilerplate
   administrativo do Senado.** Todo `REQ` de licença para missão oficial de senador tem uma cláusula
   fixa de custeio ("com ônus para o Senado Federal com passagens, diárias e seguro-viagem"/"passagens
   aéreas e seguro viagem"). Essa cláusula bate na keyword `seguro-viagem` independentemente do assunto
   real da missão (conferências de tecnologia, sessões do Mercosul, visitas técnicas, etc.) -- não tem
   nenhuma relação com a política pública de seguro viagem. Confirmei o padrão lendo o texto integral de
   5 amostras espalhadas entre 2023 e 2026 (todas idênticas na estrutura) antes de reprovar o bloco
   inteiro sem revisar linha a linha (HANDOFF §3-B item 3/passo 6 da automação).
2. **Único aprovado, `CD|PL 3120/2025`**, é match direto e inequívoco: "Dispõe sobre a obrigatoriedade
   de contratação de seguro viagem para brasileiros em viagens internacionais e dá outras providências"
   -- ementa e keywords oficiais da Câmara batem exatamente com o objeto do tema.
3. **6 dos 9 candidatos da Câmara mencionam "seguro viagem" só como referência cruzada/comparação
   dentro de um dispositivo sobre outro assunto**, não como o objeto do projeto:
   - `CD|PL 4256/2020` (Programa Ganhe o Mundo, intercâmbio estudantil): seguro viagem é um item de
     custo citado ao lado de vistos e taxas.
   - `CD|PL 3064/2025` (Cadastro Nacional de Viagens de Risco): apólice de seguro-viagem é um campo
     opcional do cadastro ("se houver", inciso VI do art. 4º) -- o projeto regula proteção consular em
     atividades de risco no exterior, não exige contratação de seguro viagem.
   - `CD|PL 3101/2025` (repatriação de corpo de brasileiro falecido no exterior): cobertura de seguro
     viagem/funerário aparece só como critério de exclusão do benefício, não como objeto do projeto.
   - `CD|PL 3119/2026` (seguro obrigatório para turismo de aventura): a justificativa usa "seguro
     viagem" apenas como analogia histórica ("assim como o seguro viagem se tornou exigência comum...")
     para justificar a nova exigência, que é sobre atividade de risco, não viagem internacional.
   - `CD|PL 180/2021` (seguro-saúde obrigatório para estrangeiro que entra no Brasil): o dispositivo
     legal exige seguro-*saúde*, não seguro-viagem; a justificativa cita seguro viagem apenas como
     contexto histórico de uma exigência revogada, direção oposta ao tema (estrangeiro entrando, não
     brasileiro saindo).
4. **3 RICs quase idênticos (`3479`, `3481`, `4502`/2024)** pedem informações sobre os gastos de uma
   viagem oficial específica (viagem da primeira-dama a Nova York); "seguro viagem" aparece só como um
   dos itens de despesa relatados na resposta a um pedido de LAI anterior, não é objeto do pedido de
   informação em si.
5. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 158 linhas, bem abaixo do teto de 1000).
6. **Volume de aprovação implausivelmente baixo?** Considerei essa hipótese (HANDOFF §3-B item 6) mas
   não reabri o recall: o padrão de ruído do REQ é sistemático e mecanicamente comprovado (cláusula de
   custeio idêntica em todas as amostras), e os 9 candidatos da Câmara foram lidos individualmente no
   texto integral -- não é um corte precoce por keyword insuficiente, é o tema real sendo raro na base
   (a maior parte da legislação sobre seguro viagem para brasileiros no exterior ainda não avançou além
   de 1 PL).

## Aprovados (1)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|PL 3120/2025 | Dispõe expressamente sobre a obrigatoriedade de contratação de seguro viagem para brasileiros em viagens internacionais -- objeto central do tema. |

## Reprovados (157), agrupados por padrão

**Cláusula-padrão de custeio de licença para missão oficial no Senado (149)** -- todo REQ de licença
tem a fórmula fixa "com ônus para o Senado Federal com passagens, diárias e seguro-viagem"; o assunto
real de cada missão (conferências, sessões do Mercosul/Parlatino, visitas técnicas, feiras) não tem
nenhuma relação com a política de seguro viagem, o termo é só item de custeio administrativo:
SF|REQ 68/2023, SF|REQ 328/2023, SF|REQ 442/2023, SF|REQ 452/2023, SF|REQ 17/2024, SF|REQ 18/2024,
SF|REQ 34/2024, SF|REQ 57/2024, SF|REQ 68/2024, SF|REQ 122/2024, SF|REQ 257/2024, SF|REQ 284/2024,
SF|REQ 322/2024, SF|REQ 362/2024, SF|REQ 369/2024, SF|REQ 423/2024, SF|REQ 456/2024, SF|REQ 500/2024,
SF|REQ 502/2024, SF|REQ 504/2024, SF|REQ 506/2024, SF|REQ 508/2024, SF|REQ 509/2024, SF|REQ 511/2024,
SF|REQ 534/2024, SF|REQ 644/2024, SF|REQ 648/2024, SF|REQ 650/2024, SF|REQ 656/2024, SF|REQ 719/2024,
SF|REQ 8/2025, SF|REQ 9/2025, SF|REQ 14/2025, SF|REQ 15/2025, SF|REQ 19/2025, SF|REQ 23/2025,
SF|REQ 30/2025, SF|REQ 31/2025, SF|REQ 33/2025, SF|REQ 37/2025, SF|REQ 57/2025, SF|REQ 59/2025,
SF|REQ 65/2025, SF|REQ 69/2025, SF|REQ 72/2025, SF|REQ 77/2025, SF|REQ 92/2025, SF|REQ 99/2025,
SF|REQ 102/2025, SF|REQ 104/2025, SF|REQ 105/2025, SF|REQ 113/2025, SF|REQ 117/2025, SF|REQ 123/2025,
SF|REQ 125/2025, SF|REQ 128/2025, SF|REQ 135/2025, SF|REQ 140/2025, SF|REQ 143/2025, SF|REQ 160/2025,
SF|REQ 161/2025, SF|REQ 211/2025, SF|REQ 221/2025, SF|REQ 223/2025, SF|REQ 231/2025, SF|REQ 237/2025,
SF|REQ 248/2025, SF|REQ 250/2025, SF|REQ 289/2025, SF|REQ 297/2025, SF|REQ 299/2025, SF|REQ 311/2025,
SF|REQ 320/2025, SF|REQ 321/2025, SF|REQ 323/2025, SF|REQ 328/2025, SF|REQ 339/2025, SF|REQ 361/2025,
SF|REQ 388/2025, SF|REQ 396/2025, SF|REQ 401/2025, SF|REQ 404/2025, SF|REQ 405/2025, SF|REQ 406/2025,
SF|REQ 400/2025, SF|REQ 416/2025, SF|REQ 450/2025, SF|REQ 484/2025, SF|REQ 494/2025, SF|REQ 497/2025,
SF|REQ 503/2025, SF|REQ 505/2025, SF|REQ 507/2025, SF|REQ 509/2025, SF|REQ 512/2025, SF|REQ 513/2025,
SF|REQ 516/2025, SF|REQ 518/2025, SF|REQ 526/2025, SF|REQ 531/2025, SF|REQ 541/2025, SF|REQ 556/2025,
SF|REQ 559/2025, SF|REQ 561/2025, SF|REQ 562/2025, SF|REQ 565/2025, SF|REQ 568/2025, SF|REQ 575/2025,
SF|REQ 580/2025, SF|REQ 581/2025, SF|REQ 583/2025, SF|REQ 604/2025, SF|REQ 614/2025, SF|REQ 635/2025,
SF|REQ 636/2025, SF|REQ 639/2025, SF|REQ 640/2025, SF|REQ 654/2025, SF|REQ 718/2025, SF|REQ 742/2025,
SF|REQ 747/2025, SF|REQ 757/2025, SF|REQ 763/2025, SF|REQ 1/2026, SF|REQ 7/2026, SF|REQ 14/2026,
SF|REQ 15/2026, SF|REQ 18/2026, SF|REQ 25/2026, SF|REQ 38/2026, SF|REQ 45/2026, SF|REQ 67/2026,
SF|REQ 78/2026, SF|REQ 86/2026, SF|REQ 91/2026, SF|REQ 92/2026, SF|REQ 98/2026, SF|REQ 103/2026,
SF|REQ 128/2026, SF|REQ 130/2026, SF|REQ 149/2026, SF|REQ 157/2026, SF|REQ 165/2026, SF|REQ 180/2026,
SF|REQ 189/2026, SF|REQ 205/2026, SF|REQ 208/2026, SF|REQ 229/2026, SF|REQ 292/2026.
(Os dois REQ que citam a ANAC nominalmente -- `165/2026`, missão bilateral com a ANAC, e `180/2026`,
acompanhar comitiva da ANAC -- seguem o mesmo padrão: "seguro-viagem" é só a cláusula de custeio, o
requerimento não trata da política de seguro viagem.)

**Menção incidental em dispositivo/justificativa sobre outro assunto (5)** -- ver detalhamento por caso
no item 3 das observações acima:
CD|PL 4256/2020, CD|PL 180/2021, CD|PL 3064/2025, CD|PL 3101/2025, CD|PL 3119/2026.

**RIC sobre gastos de viagem oficial específica (3)** -- "seguro viagem" é item de despesa relatado,
não objeto do pedido de informação (ver item 4 das observações):
CD|RIC 3479/2024, CD|RIC 3481/2024, CD|RIC 4502/2024.
