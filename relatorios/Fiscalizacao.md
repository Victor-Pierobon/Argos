# Fiscalização

## Resumo

- **Candidatos brutos**: 754 (Câmara 632 + Senado/Congresso 122, após `--exigir-anac`)
- **Aprovados**: 77 (10%)
- **Reprovados**: 677
- **Filtro usado**: `--exigir-anac` (decidido previamente, ver commit `8c2a761`)
- **Keywords**: já prontas em `config/keywords.json` (radar SIGALEI nº 59)

## Observações e decisões não óbvias

1. **Maior bloco de ruído (327 linhas) é menção incidental só a "ANAC"**: sem nenhuma keyword
   específica do tema (fiscalização/auditoria/inspeção/certificação/auto de infração/multa/poder de
   polícia) batendo no texto — a proposição só cita a ANAC como órgão regulador ou destinatário de
   requerimento, tratando de outro assunto (bagagem, tarifa, direitos do passageiro, drones, acidente,
   infraestrutura, resolução de consumo etc.). Amostra ampla lida (linhas 1–60, 120–159, 250–289 do
   bloco) confirma o padrão sem exceção.
2. **Acordos bilaterais de serviços aéreos (61 mensagens `MSC`)**: quase todas batem só em
   "inspeção"/"certificação" — conferido o texto integral de uma delas (`CD|MSC 205/2016`, id 2083763):
   é a cláusula-padrão de reconhecimento mútuo de certificados de aeronavegabilidade e direito de
   inspeção de aeronaves entre os dois países, presente em praticamente todo acordo do tipo (ICAO
   template) — não é dispositivo específico sobre a competência fiscalizatória da ANAC. Reprovadas
   todas as 61 (mesmo as poucas com keyword mais rica, que na leitura se revelaram relatórios
   orçamentários bimestrais ou acordos econômicos do Mercosul sem relação com o tema).
3. **Filtro automático por palavra-chave na ementa cortaria recall real**: um pré-filtro heurístico
   (`bagagem`, `aeroporto`, `acidente` etc. → reprovar automaticamente) teria descartado por engano
   ~20 RICs genuinamente sobre fiscalização só porque a ementa também cita um aeroporto ou um incidente
   (ex.: `RIC 3230/2024` — "procedimentos de supervisão e fiscalização da Concessão do Aeroporto
   Internacional de Macapá" batia em "aeroporto"). Corrigido rodando uma segunda varredura que busca
   os termos do tema (fiscaliza/supervis/audit/inspec/certific/autua/penalidade/sancion) diretamente na
   ementa de todo o lote antes reprovado — recuperou 21 aprovações que teriam sido perdidas
   silenciosamente (ver lista de aprovados, blocos "RIC específico" e "balonismo").
4. **TFAC (Taxa de Fiscalização da Aviação Civil) é o dispositivo mais direto do tema**: aprovadas
   todas as proposições cujo objeto central é essa taxa (que financia a fiscalização da ANAC), mesmo
   quando o verbo é só "atualizar valor" ou "reduzir taxa de emissão de certificado".
5. **Bilonismo (balões de ar quente turístico, 5 PLs de 2025 no mesmo período)**: só aprovados os que
   centram o objeto em certificação/licenciamento/habilitação/fiscalização do operador
   (`PL 3004/2025`, `PL 3012/2025`); os que só classificam a atividade como turística/desportiva ou
   tratam de seguro obrigatório sem esse foco (`PL 3002`, `PL 3020`, `PL 3029`, `PL 3068/2025`) foram
   reprovados — mesmo critério do "dispositivo real vs. menção incidental".
6. **VANT/drone**: aprovadas só as que estabelecem regime de licenciamento/operação/diretrizes gerais
   sob competência da ANAC (`PL 16/2015`, `PL 2845/2015`, `PL 7529/2017`, `PL 1233/2015`,
   `PLS 306/2015`). Reprovados usos específicos (agricultura, forças de segurança/policiais, tipificação
   penal de uso malicioso) e o `PL 2871/2023` (Sinavarp, sistema de registro) — este último já
   sinalizado em HANDOFF §5 como possível "achado fora do tema" para um futuro tema "Drones", mantido
   fora daqui por consistência.
7. **"Programa Voo Simples" (`MPV 1089/2021` → `PLV 5/2022` → `VET 30/2022`)**: aprovado — a lei
   resultante simplifica a competência de certificação/licenciamento da ANAC para aeródromos e aviação
   regional; texto do `PLV 5/2022` veio com falha de extração de PDF (fontes com encoding customizado,
   texto ilegível), decisão tomada com base na ementa/keywords do `MPV 1089/2021` que lhe deu origem
   (mesmo objeto) — gap de extração já conhecido, ver HANDOFF §5.
8. **Governança de agências reguladoras (inclui ANAC)**: aprovadas proposições sobre gestão, controle
   social, orçamento e capacidade fiscalizatória do conjunto de agências reguladoras federais (inclui
   ANAC nominalmente ou por lista de leis alteradas) — dispositivo real embutido em lei mais ampla.
   Reprovada uma proposição correlata (`PL 309/2022`) por tratar apenas de recondução de mandato de
   dirigentes, sem tocar fiscalização/auditoria.
9. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 754 linhas, abaixo do teto de 1000).

## Aprovados (77), agrupados por padrão

**TFAC — Taxa de Fiscalização da Aviação Civil (4)**: dispositivo direto sobre a taxa que financia a
fiscalização da ANAC — `CD|PL 3011/2015`, `CD|PDC 583/2017`, `CD|PL 2835/2019`, `SF|PL 2835/2019`.

**Governança/auditoria/orçamento das agências reguladoras, inclui ANAC (17)**: gestão, controle social,
carreiras, capacidade fiscalizatória e impacto orçamentário sobre a fiscalização — `CD|PL 2910/2015`,
`CD|PL 6621/2016`, `CD|PL 4252/2015`, `CN|VET 33/2016`, `CN|VET 23/2019`, `SF|PLS 495/2015`,
`SF|REQ 58/2024`, `SF|REQ 55/2025`, `SF|REQ 40/2025`, `SF|REQ 63/2025`, `SF|REQ 30/2026`,
`SF|REQ 58/2026`, `CD|RIC 3603/2024`, `CD|RIC 4153/2025`, `CD|RIC 2081/2026`, `CD|PL 4737/2024`
(veda nomeação de dirigente da ANAC com conflito de interesse — fiscalização da própria agência).

**Regulamenta profissão/licença/certificação sob competência da ANAC (12)**: `CD|PL 6172/2016`,
`CD|PL 10619/2018`, `CD|PL 602/2021`, `CD|PL 1996/2021`, `CD|PL 3892/2021`, `CD|PDL 726/2019`,
`CD|PDL 119/2021`, `CD|PL 1884/2024`, `SF|PL 1884/2024`, `CD|PL 4799/2025`, `CD|PL 1158/2026`,
`CD|RIC 778/2020` (regras de licença de comissário de voo).

**Licenciamento/regulação geral de VANTs/drones sob competência da ANAC (5)**: `CD|PL 16/2015`,
`CD|PL 2845/2015`, `CD|PL 7529/2017`, `CD|PL 1233/2015`, `SF|PLS 306/2015`.

**Balonismo — certificação/licenciamento do operador (2)**: `CD|PL 3004/2025`, `CD|PL 3012/2025`.

**Táxi aéreo/drones agrícolas operando irregularmente (2)**: `CD|PL 2273/2019` (tipifica táxi aéreo
clandestino), `SF|REQ 8/2026` (audiência pública sobre 75% dos drones agrícolas irregulares).

**Dispositivo direto sobre fiscalização/transparência/regime de segurança operacional da ANAC (5)**:
`CD|PL 5047/2020`, `CD|PL 3607/2025`, `CD|PL 3892/2025`, `CD|PL 6953/2025`, `CD|PL 4257/2021`
(obrigatoriedade de inspeção de bagagem despachada).

**Programa Voo Simples — simplifica competência de certificação da ANAC (3)**: `CD|MPV 1089/2021`,
`CD|PLV 5/2022`, `CN|VET 30/2022`.

**Regulação ampla da aviação comercial (1)**: `SF|PL 4567/2023`.

**RIC inteiramente sobre fiscalização/regulação de um serviço ou operação pela ANAC (26)**:
`CD|RIC 1045/2019`, `CD|RIC 106/2020`, `CD|RIC 56/2020`, `CD|RIC 2892/2017`, `CD|RIC 3131/2024`,
`CD|RIC 3230/2024`, `CD|RIC 8025/2025`, `CD|RIC 6599/2025`, `CD|RIC 1248/2025`, `CD|RIC 1477/2026`,
`CD|RIC 1654/2026`, `CD|RIC 1659/2026`, `CD|RIC 1685/2026`, `CD|RIC 2282/2026`, `CD|RIC 1403/2026`,
`CD|RIC 117/2026`, `CD|RIC 1418/2026`, `CD|RIC 5088/2025`, `CD|RIC 8012/2025`, `CD|RIC 4529/2024`,
`CD|RIC 4531/2024`, `CD|RIC 4532/2024`, `CD|RIC 4618/2024`, `CD|RIC 4657/2024` (família de RICs sobre
liberação/fiscalização do transporte de baterias de lítio em aeronaves após incidente com carga dos
Correios), `CD|PL 859/2015` (regula competência da ANAC sobre aviação pública/estatal).

## Reprovados (677), agrupados por padrão

**Menção incidental só à ANAC, sem nenhum termo do tema (327)** — a proposição cita a ANAC como
destinatária ou órgão regulador, mas o objeto real é outro (bagagem, tarifa, direitos do passageiro,
drones, acidente, infraestrutura, resolução de consumo, nomeação de diretor etc.). Lista completa
disponível na planilha piloto (`Monitoramento_Piloto_Fiscalizacao.xlsx`, coluna "Motivo da
sinalização" = "Menção incidental à ANAC...").

**Acordos bilaterais de serviços aéreos — cláusula-padrão de inspeção/certificação de aeronaves (61)**
— mensagens `MSC` de ratificação de tratado; cláusula ICAO-padrão presente em quase todo acordo do
tipo, sem dispositivo específico sobre a fiscalização da ANAC (inclui os poucos casos "ricos" em
keyword que na leitura eram relatórios orçamentários bimestrais ou acordos econômicos do Mercosul).

**Direito do consumidor/passageiro — multa/fiscalização é só cláusula de penalidade (103)** — bagagem,
tarifa, assento, reembolso, cancelamento, overbooking, transferência de bilhete etc.; o objeto real do
PL é o direito do consumidor, não a fiscalização da ANAC em si.

**Transporte de animais domésticos/de assistência (17)** — mesmo padrão de menção incidental a
multa/fiscalização dentro de PL sobre direito do passageiro.

**Órgão ou lei sem relação com a fiscalização da ANAC (26)** — PL/MPV/VET/PLP de outro objeto
(reforma administrativa, tributos — IBS/CBS/ITCMD/IPVA, comércio exterior, mineração, proteção de
dados, previdência complementar, malha rodoviária, incêndios florestais, Plano Nacional sobre Mudança
do Clima, IA, infraestrutura digital) em que a ANAC aparece só numa lista genérica de leis/agências
afetadas.

**Requerimento de informação sobre evento pontual, não sobre fiscalização como política (24)** —
Alitalia, Ita Linhas Aéreas, Voepass (acidente), Chapecoense, aeronave sancionada Aviacon Zitotrans,
contrabando de ouro, Prime Aviation, concurso público/servidores, contratos de TI.

**Sustar a Resolução ANAC nº 400 — direitos do passageiro, não fiscalização (4)**.

**Uso específico de VANT/drone sem ser sobre licenciamento pela ANAC (7)** — uso agrícola, uso por
forças de segurança pública/Forças Armadas.

**Tipificação penal, não fiscalização administrativa (4)** — Código Penal, Lei das Contravenções,
porte de arma a bordo.

**Acessibilidade/política social — menção incidental (6)** — TEA, sono reparador, translado funerário.

**Veto/MPV de crédito extraordinário ou orçamento da União (2)** — menção à ANAC incidental.

**Demais casos sem padrão comum (96)** — lidos individualmente; menção incidental a termo do tema
(multa/auditoria/inspeção/certificação) em proposição cujo objeto real é outro, sem dispositivo
operativo específico sobre a fiscalização da ANAC. Motivo por linha disponível na planilha piloto.
