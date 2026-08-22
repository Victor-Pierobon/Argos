# Direitos do Consumidor

- Flag: `--exigir-aviacao`
- Keywords: `direito do consumidor`, `direitos do consumidor`, `CDC`, `PROCON`, `indenização`,
  `indenizações`, `reclamação`, `reclamações`, `Resolução 400` (já prontas em `config/keywords.json`,
  não alteradas nesta sessão).
- Piloto: 633 linhas (Câmara 4482→478, Senado 908→155 após `--exigir-aviacao`).
- **Aprovados: 139 | Reprovados: 494**

## Método de curadoria

Cinco das nove keywords (`indenização`, `indenizações`, `reclamação`, `reclamações` — sozinhas ou
combinadas — e em menor medida `CDC`/`direito(s) do consumidor`) são termos genéricos que aparecem em
qualquer proposição com linguagem jurídica comum, e o filtro `--exigir-aviacao` só exige que a
proposição *mencione* aviação em algum ponto do texto integral, não que a keyword em si esteja em
contexto de aviação. Isso gerou um volume grande de falsos positivos: proposição sobre tema totalmente
diverso (tratado internacional, crédito orçamentário, reorganização ministerial, Estatuto da Criança)
que cita "indenização"/"reclamação" num artigo qualquer e cita aviação incidentalmente em outro.

Curadoria feita por amostragem em vez de linha a linha: agrupei as 633 linhas por combinação de
keywords batidas, conferi amostras de cada grupo grande contra a ementa completa (e, nos casos
ambíguos, o texto integral via `cache/`), e validei o padrão de ruído antes de reprovar o bloco inteiro.
Também rodei uma varredura ampla (regex de termos de aviação mais abrangente — `avião/aviões`,
`bagagem`, `embarque`, números de lei do CBA/ANAC/CDC por extenso) sobre o que teria sido reprovado por
padrão, para capturar aprovações verdadeiras que a keyword genérica isolada escondia (achei 4 casos
assim, listados abaixo). A marcação completa (`SIM` + motivo por linha) está em
`Monitoramento_Piloto_DireitosdoConsumidor.xlsx`, colunas "Sinalizado para exclusão (curadoria)?" e
"Motivo da sinalização" — é a trilha de auditoria linha a linha; este relatório resume os padrões.

## Reprovados (494)

**Ruído por keyword genérica sem relação com o tema (471 linhas).** Ementa não tem qualquer dispositivo
sobre direitos do consumidor/aviação — a keyword bateu em contexto totalmente alheio: acordos
internacionais (dupla tributação, cooperação, investimento), créditos orçamentários extraordinários,
reorganização de ministérios, estatuto de agências reguladoras/empresas estatais, ECA, Código Eleitoral,
tratados de transporte marítimo/ferroviário, etc. Amostra (lista completa nas colunas de auditoria do
piloto): `CD|PL 297/2015`, `CD|MSC 26/2016`, `CD|PLV 20/2016`, `CD|PL 8009/2017`, `CD|MSC 73/2018`,
`CD|PLP 111/2021`, `CD|MSC 623/2024`, `CD|PLP 240/2025`, `CD|PL 1093/2025`, `SF|PLS 44/2015`,
`SF|PLS 167/2015`, `SF|PLS 485/2018` — e outras ~459 no mesmo padrão.

**Acidente aéreo, não direitos do consumidor (7 linhas).** Trata de indenização/responsabilidade por
morte, lesão ou seguro em acidente aéreo — pertence ao tema Acidentes Aéreos, não a CDC/PROCON:
`CD|PL 5031/2024`, `CD|PL 5033/2024`, `SF|PL 3693/2019`, `SF|PL 4494/2019`, `SF|PLS 509/2017`,
`SF|PLS 612/2015`, `SF|REQ 37/2019`.

**Institucional/infraestrutura, não consumidor (16 linhas).** Regula a agência ou a infraestrutura em
si (governança da ANAC, concessão de aeroporto, VANT/drone, acordo bilateral de serviços aéreos, regime
tributário), sem dispositivo de direito do consumidor: `CD|PL 6621/2016`, `CN|VET 23/2019`,
`CD|PL 6953/2025`, `SF|PLS 258/2016`, `CD|MSC 866/2025`, `CD|PL 7529/2017`, `CD|PL 9425/2017`,
`SF|PLS 167/2017`, `SF|PL 3611/2021`, `SF|PLS 499/2017`, `CD|PL 3860/2025`, `CD|PLP 44/2024`,
`CD|PDL 16/2024`, `CD|MSC 579/2016`, `CD|MSC 36/2020`, `CD|MSC 39/2024`.

## Decisões não óbvias (registro de julgamento)

- **PDC/PDL/PDS que sustam a Resolução 400/2016 da ANAC** (bagagem, condições gerais de transporte):
  aprovados. Embora o critério padrão reprove "contestação pontual de resolução de agência", a
  Resolução 400 É o objeto central do tema (é uma das 9 keywords) — sustar seus artigos é ataque direto
  aos direitos de consumidor que ela instituiu, não uma contestação incidental.
- **Transporte de animais de estimação/assistência emocional em aeronaves** (`CD|PL 1423/2024`,
  `CD|PL 1479/2024`, `CD|PL 1493/2024`, `CD|PL 2705/2025`, `CD|RIC 1193/2021`): aprovados, por
  analogia com outras regras de condição de serviço já aprovadas (bagagem, assentos, acessibilidade).
  HANDOFF §5 lista PLs de pets como "não incorporados a nenhum tema" numa curadoria anterior — reli
  isso como "não havia tema que os cobrisse ainda", não como uma exclusão deliberada do escopo de
  Direitos do Consumidor.
- **MPV 925/2020 (`CN|VET 37/2020`) e PLV 23/2020**: medidas emergenciais de aviação civil por conta da
  pandemia — aprovados porque essa MP instituiu as regras de crédito/voucher em vez de reembolso
  imediato, uma mudança substantiva em direitos do consumidor, mesmo a ementa não citando
  "consumidor"/"CDC" explicitamente.
- **Fundo Garantidor do Transporte Aéreo — FGTA** (`CD|PL 3505/2019`): aprovado — fundo existe para
  proteger financeiramente o consumidor em caso de falência de companhia aérea.
- **RIC sobre situação da Voepass** (`CD|RIC 3285/2024`, `CD|RIC 736/2025`) e RICs genéricos sobre
  situação de aeroportos/concessões: reprovados — são sobre a saúde operacional/financeira da empresa
  ou infraestrutura, não sobre reclamação/direito de consumidor específico.

## Mesclagem

139 linhas aprovadas mescladas em `Monitoramento_ANAC_Definitivo.xlsx` por nome de coluna, dedup por
`(Chave Proposição, Tema)` — 0 duplicatas encontradas (arquivo foi de 2137 para 2276 linhas).
