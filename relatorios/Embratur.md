# Tema: Embratur

- Candidatos brutos: 500 (Câmara 375, Senado+Congresso 125 — teto de 500 no piloto atingido pelo volume
  de "turismo" genérico; ver abaixo, não indica corte de recall real na busca).
- Aprovados: 17. Reprovados: 483.
- Flag usada: `--exigir-aviacao`.
- Keywords: `Embratur`, `turismo`, `turismos`.
- Checagem do gap de tipo (HANDOFF §5): base manual confirmada (`Monitoramento_Consolidado.xlsx`) tem
  só 2 linhas para o tema, ambas `PL` — sem predominância de REQ/RQS/OFC/MPOR/PUB, não se aplica o gap
  conhecido. Distribuição de tipos do piloto: PL 210, RIC 91, MSC 51, REQ 37, VET 36, PLS 22, MPV 21,
  PLV 9, PDL 7, PDC 6, PLP 5, PEC 4, PDS 1.
- **Achado de metodologia**: a keyword `turismo` sozinha bateu em 461/500 linhas (92%) e é extremamente
  genérica — batida no texto integral, não na ementa, e na amostra validada quase nunca reflete o
  objeto real da proposição. Essas mesmas keywords (`turismo`/`turismos`) também existem no tema
  separado **"Turismo"** já cadastrado em `config/keywords.json`. Como o objeto deste tema é a autarquia
  Embratur especificamente (não o setor de turismo em geral, que é escopo do tema "Turismo"), a
  curadoria tratou hits só em `turismo` (sem `embratur`) como fora de escopo por padrão, validando por
  amostragem (20 linhas iniciais + as 74 cujo texto da ementa também menciona "turis*") — nenhuma delas
  era sobre a Embratur como instituição, mandato ou financiamento. As 2 linhas já confirmadas na base
  manual (`SF|PL 545/2024`, `CD|PL 7425/2017`) batem via keyword `embratur` (a segunda está nos
  aprovados abaixo; a primeira corresponde à `CD|MPV 1207/2024`, que virou a `PL 545/2024` no Senado —
  mesmo teor, ver aprovados), confirmando que a keyword `embratur` sozinha captura os casos reais sem
  falso-negativo.
- Curadoria das 39 linhas que bateram em `embratur` (com ou sem `turismo` junto) foi feita
  individualmente, incluindo checagem de contexto no texto integral (`cache/textos/`) para casos
  ambíguos — ver critérios abaixo.

## Aprovados (17)

Institui/reestrutura a Embratur diretamente: `CD|PL 7425/2017` e `CD|PL 3982/2019` (autorizam a criação
da Agência Brasileira de Promoção do Turismo — Embratur), `CD|MPV 907/2019` e `CD|PLV 8/2020` (institui
a nova Embratur — Agência Brasileira de Promoção Internacional do Turismo — e extingue o antigo
Instituto Brasileiro de Turismo, também chamado Embratur), `CN|VET 15/2020` (veto parcial à PLV 8/2020,
mesma matéria), `CD|MPV 1207/2024` (atualiza o regime jurídico da Embratur, Lei 14.002/2020 e Lei
11.771/2008 — mesmo teor que virou a `SF|PL 545/2024` já presente na base manual confirmada).

Financiamento/orçamento direto da Embratur: `SF|PL 3737/2020` (destina 25% da contrapartida de outorgas
aeroportuárias do FNAC à Embratur), `CN|VET 11/2023` (veto a dispositivo que destinava 5% da arrecadação
do Sesc/Senac à Embratur para custeio e promoção internacional do turismo — checado no texto integral do
veto), `CD|PL 969/2020` (destinação orçamentária para promoção internacional do turismo durante a
pandemia — mandato central da Embratur), `CD|PLV 9/2023` (contém o mesmo dispositivo de financiamento
vetado depois pela `VET 11/2023`), `CN|VET 29/2024` (veto ao art. 14-A que atribuía à Embratur, junto ao
Ministério do Turismo, competência para ações de marketing de promoção do país como destino turístico —
checado no texto integral do veto).

Requerimento/informação com pauta centrada na Embratur (checado no texto integral): `CD|RIC 4658/2024`
(pedido de informação fundamentado inteiramente nas projeções e dados da Embratur sobre recordes de
turismo internacional), `SF|REQ 7/2023`, `SF|REQ 11/2023`, `SF|REQ 20/2023` (requerimentos de audiência
pública na Comissão de Desenvolvimento Regional e Turismo do Senado com convite explícito ao presidente
da Embratur/pauta sobre políticas internacionais de turismo conduzidas pela Embratur), `CD|RIC 186/2020`
(questiona o Ministério da Defesa sobre exploração turística em Fernando de Noronha motivada por
declaração pública do presidente da Embratur, que é o ator central da matéria).

Mantido por ambiguidade real, decisão conservadora que preserva recall (guardrail desta automação):
`CD|PL 22/2015` (estende programas de fomento à cultura a projetos de "Turismo Receptivo" — mandato
central da Embratur, "regula/financia o setor diretamente" mesmo embutido em lei de fomento cultural
mais ampla — mas o texto integral verificado não cita a agência pelo nome).

## Reprovados (483) — agrupados por padrão

- **Keyword genérica `turismo` sem `embratur`** (461 linhas): bate no texto integral em ponto alheio ao
  objeto real da proposição, ou trata de Ministério do Turismo, agências/guias de turismo, turismo
  doméstico, vistos de turista, turismo sexual, hotelaria etc. — escopo do tema separado "Turismo", não
  da autarquia Embratur especificamente. Validado por amostragem (ementas de free trade zone, CLT,
  Estatuto da Criança, crédito extraordinário genérico, entre outras totalmente alheias ao turismo
  também apareceram nesse grupo, confirmando que o hit é incidental). Lista completa das 461 chaves
  disponível na coluna `Motivo da sinalização` do `Monitoramento_Piloto_Embratur.xlsx` (não reproduzida
  aqui por volume).
- **Lei de crédito extraordinário / remuneração de servidores / criação de carreiras**, Embratur aparece
  só como um item entre dezenas de órgãos em tabela orçamentária/administrativa, sem dispositivo
  operativo específico sobre ela: `CD|PL 4250/2015`, `CD|PL 4253/2015`, `CD|MPV 667/2015`,
  `CD|MPV 839/2018`, `CD|MPV 989/2020`, `CD|MPV 1170/2023`, `CD|PLV 16/2023`, `CD|MPV 1286/2024`,
  `CD|PL 1466/2025`, `CN|VET 35/2016` (veto à PL 4253/2015), `CN|VET 32/2016` (veto à PL 4250/2015).
- **RIC genérico de lista padrão de órgãos consultados**, Embratur é só um dos órgãos possivelmente
  consultados, não é o objeto da pergunta: `CD|RIC 814/2021`, `CD|RIC 815/2021` (controle sanitário em
  voos), `CD|RIC 262/2026` (repasses a escola de samba).
- **Menção incidental em justificativa/nota de rodapé** (referência histórica a outro projeto apensado
  ou fonte bibliográfica), sem dispositivo operativo na proposição em si: `CD|PL 6426/2019` (altera
  capital estrangeiro em empresas aéreas, cita Embratur só ao descrever histórico do PL 2724/2015
  apensado), `SF|PL 4495/2020` (resorts integrados; "embratur" só aparece em link de nota de rodapé da
  justificativa).
- **Pedido administrativo de licença para missão oficial**, menção à Embratur é só contextual ao motivo
  da viagem, sem matéria de política pública: `SF|REQ 324/2023`, `SF|REQ 330/2023` (missão oficial em
  Lisboa).
- **Fora de escopo, menção incidental**: `CD|RIC 3255/2017` (Resolução ANAC 400, sobre competência da
  ANAC), `CD|PL 4286/2023` (denominação de aeroporto), `CD|RIC 1392/2026` (isenção de vistos para
  chineses, foco no Itamaraty).
- **Embratur listada só como possível parceira de cooperação técnica** entre seis órgãos citados, sem
  dispositivo operativo específico: `CD|PL 3692/2026` (Estatuto Nacional dos Guias de Turismo).

## Observações

- Marcação SIM/motivo aplicada por `openpyxl` no piloto (`Monitoramento_Piloto_Embratur.xlsx`), colunas
  fixas (54 e 55) para evitar sobrescrita entre as duas colunas extras.
- Merge na Definitiva por nome de coluna, dedup por `(Chave Proposição, Tema)` — 17 inseridos, 0
  duplicatas.
