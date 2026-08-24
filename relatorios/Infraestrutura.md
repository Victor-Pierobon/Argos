# Infraestrutura

**Resultado: 1757 candidatos → 273 aprovados (~15,5%).**

## Contexto

Piloto inicial com `--exigir-aviacao` saiu com 4030 linhas (acima do teto de 1000 do circuito de
segurança), gerado por uma sessão automática que escreveu `LOOP_STOP` e parou o loop sem curar. A
pedido do usuário, mantidas as keywords e a flag originais (`--exigir-aviacao`) e feita curadoria
manual completa das 1757 linhas, em vez de restringir o vocabulário ou trocar de flag.

## Por que o volume ficou tão ruidoso

As keywords `investimento`/`investimentos`/`obra`/`obras` são termos de uso comum em qualquer
proposição de infraestrutura (rodovia, ferrovia, porto, energia), não específicos de aviação — 84%
dos candidatos batiam só nessas duas palavras genéricas em texto integral totalmente alheio ao setor
aéreo. Um agravante estrutural específico deste tema: **o nome oficial do Ministério ("Ministro de
Portos e Aeroportos") contém a palavra "aeroportos"**, então qualquer RIC dirigido a esse ministro
sobre **portos fluviais/marítimos** (ex.: o programa IP4 de recuperação de portos na Amazônia,
hidrovias, "Porto Sul") passava pelo filtro `--exigir-aviacao` mesmo sem nenhuma relação com aviação.
Esse padrão sozinho respondeu por dezenas de falsos positivos.

## Metodologia de curadoria

Curadoria em duas camadas, não em blocos de 150 (o volume e a heterogeneidade tornavam blocos
sequenciais ineficientes):

1. **Classificador validado por padrão de ementa**: normaliza a ementa (remove acento), remove a
   menção ao nome do Ministério antes de checar termo de aviação (evita a colisão porto/aeroporto
   descrita acima), e classifica em aprovar/reprovar/ambíguo cruzando presença de termo forte de
   aviação (aeroporto, aeródromo, aeronáutica, pista, hangar, FNAC etc.) com termos de obra/investimento
   genuínos vs. um dicionário de padrões de ruído conhecido (tarifa, denominação de aeroporto,
   rodovia/ferrovia/porto, aeronave oficial/FAB, drone, bagagem etc.). Validado a cada iteração contra
   `CD|RIC 1072/2025`, o único item da base manual (11 propostas) alcançável no escopo atual do
   pipeline — os outros 10 são tipos fora de escopo (`MPOR`, `PUB`) ou já não tinham nenhuma keyword
   no texto integral (ver gap abaixo).
2. **Revisão manual do bloco "ambíguo"** (176 linhas cuja ementa não bateu claramente em nenhum
   padrão): lidas uma a uma, decisão por critério do HANDOFF §3-B item 4 (dispositivo operativo real
   mirando o objeto do tema vs. menção incidental).

## Gap de recall confirmado (não corrigido, por decisão do usuário)

`CD|RIC 7696/2025` (base manual, sobre desocupação de hangar do Aeroclube do Amazonas no Aeroporto de
Flores) não tem nenhuma das keywords atuais em nenhum lugar do texto integral (`investimento`,
`obra`, `infraestrutura` — zero ocorrências) — miss estrutural de vocabulário, não de curadoria.
Registrado como pendência, sem ação.

## Falso-positivos agrupados por padrão

- **Genérico sem termo de aviação (1194)**: `investimento`/`obra` bateram em texto integral sem
  nenhuma menção a aeroporto/aeronáutica/ANAC fora do nome do Ministério — objeto totalmente alheio
  à aviação (zona franca, ciclismo, parlamentarismo, Judiciário etc.).
- **Porto fluvial/marítimo via colisão de nome de Ministério**: dezenas de RICs sobre o programa IP4
  (recuperação de portos fluviais na Amazônia — Eirunepé, Fonte Boa, Careiro da Várzea, Humaitá,
  Manicoré, Borba, Itacoatiara, Canutama, Tefé, Santa Isabel do Rio Negro, Manacapuru), "Porto Sul",
  "Porto de Manaus Moderna", hidrovias, Porto de Itajaí/Santos — batem só porque o Ministro se chama
  "de Portos **e Aeroportos**", sem relação com aviação.
- **Rodovia/ferrovia via colisão de nome de Ministério**: RICs sobre BR-101, BR-116, BR-153, BR-163,
  BR-222, BR-230, BR-308, BR-319, BR-393, BR-040, Arco Metropolitano do Recife, Transnordestina — o
  "Ministro dos Transportes, Portos e Aviação Civil" também assina sobre rodovias/ferrovias.
- **Redes aéreas de energia elétrica**: `PL 7019/2025` (FNSRAS), `PL 795/2019`, `PL 3220/2019`,
  `PL 3998/2021`, `PL 5640/2023` — "infraestrutura aérea"/"redes aéreas" aqui significa linhas de
  distribuição de energia **aéreas** (sobre postes), não aviação; colisão de sentido da palavra
  "aérea".
- **Serviço/operação, não obra**: tarifas aeroportuárias, atraso/cancelamento de voo, malha aérea
  (rede de rotas), sistemas de controle de tráfego aéreo, segurança/AVSEC, uso indevido de aeronave
  oficial/FAB — mencionam aeroporto/aviação mas não são sobre construção/investimento em
  infraestrutura física.
- **Denominação de aeroporto (homenagem)**: `Denomina "Aeroporto X"` — tema é nome, não infraestrutura
  (ex.: Aeroporto Glauber Rocha, Aeroporto Jose Fernandes Pedral Sampaio, Aeroporto de Angra dos Reis).
- **Outro tema já coberto no checklist**: indicação de diretor da ANAC, manutenção de aeroclubes,
  TEA/salas multissensoriais, cabotagem (empresas estrangeiras em voos domésticos), eVTOLs, Efeito
  Estufa (TCE-GEE), Embraer (controle acionário), marcação de assento/poltronas.
- **Mensagens de acordo bilateral de serviços aéreos (MSC)** e **MPVs de crédito extraordinário
  multi-ministério** genéricos: mesmo padrão de ruído protocolar já visto em Indicação de Diretor.

## Aprovados — categorias principais (273)

- **Grosso do volume**: RICs específicos por aeródromo pedindo cronograma/execução de obras de
  pista de pouso e decolagem em municípios do Amazonas (série de ~30 RICs de 2024 sobre municípios
  como Uarini, Carauari, Codajás, Itapiranga, Barcelos, Novo Aripuanã, Manacapuru, Boca do Acre etc.),
  e série análoga de 2016 sobre cronograma de obras/valor desembolsado do programa de investimentos
  em aeroportos regionais.
- **Fundos e regime de investimento**: FNAC (Fundo Nacional da Aviação Civil) e suas alterações
  (`PL 3767/2019`, `PL 3609/2025`), liberalização de capital estrangeiro na aviação civil (`MPV
  714/2016`/`PLV 13/2016`/`VET 30/2016`, `PLS 2/2015`), proteção orçamentária do sistema de aviação
  civil contra contingenciamento (`PLP 272/2020`).
- **Concessão/leilão de aeroportos específicos**: modelo de concessão do Aeroporto do Recife,
  Aeroporto de Navegantes, Bloco Nordeste, venda de aeroportos administrados pela Motiva, diligência
  do Senado sobre concessões aeroportuárias em geral.
- **Programa de Desenvolvimento da Aviação Regional (PDAR)** e conectividade aérea em regiões
  isoladas (`RIC 1385/2021`, `SF|PL 1612/2026`).
- **Status/situação de aeroportos nominados**: Ji-Paraná, Congonhas, Teresina, Guarujá, Foz do Iguaçu,
  aeroportos de Minas Gerais, Santos Dumont, Manaus.
- **Requisitos operacionais/estruturais em lei**: pontes de embarque (fingers) obrigatórias
  (`PL 5223/2025`), estrutura para desembarque de cargas especiais (`PL 5221/2025`), aeródromos
  estratégicos delegados a entes subnacionais (`PL 2952/2023`), radares meteorológicos de navegação
  (`RIC 1766/2016`).

## Estado

`config/keywords.json["Infraestrutura"]["status"] = "concluido"`, `CHECKLIST_TEMAS.md` marcado `[x]`.
273 linhas mescladas na Definitiva, dedup por `(Chave Proposição, Tema)`.
