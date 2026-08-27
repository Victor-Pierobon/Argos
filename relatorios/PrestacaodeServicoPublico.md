# Prestação de Serviço Público

## Resumo

- **Candidatos brutos**: 850 (Câmara 664 + Senado/Congresso 186, após `--exigir-aviacao`)
- **Aprovados**: 72
- **Reprovados**: 778
- **Piloto**: 850 linhas, abaixo do teto de 1000 — não houve `LOOP_STOP`.
- **Keywords do tema** (`serviço público`, `serviços públicos`, `serviço essencial`, `qualidade do serviço` e
  variantes): extremamente genéricas — aparecem em praticamente qualquer legislação administrativa
  (licitações, agências reguladoras em geral, servidores públicos, orçamento, tratados internacionais).
  Isso gerou volume alto com precisão muito baixa (72/850 ≈ 8,5%), padrão consistente com o gap já
  registrado em HANDOFF §5 para keywords genéricas.

## Observações e decisões não óbvias

1. **Curadoria em duas camadas.** Como nenhuma das ~850 ementas era curável 1-a-1 em custo razoável, apliquei
   primeiro um filtro de proximidade textual (regex, não versionado) sobre a própria ementa: termos de
   aviação (`aviaç`, `aére[ao]`, `aeroport`, `aeronáutic`, `aeronave`, `anac`, `voo(s)`, `passageir`,
   `aeroviár`). **687/850 (81%) não tinham nenhum desses termos na ementa** — validado por amostra
   aleatória de 40 linhas (todas confirmadas como ruído: leis de servidores públicos, terrorismo, VAT/IPVA,
   tratados internacionais, ferrovias, saneamento, autismo etc.) — reprovadas em bloco com motivo
   compartilhado (a aviação, quando mencionada no texto integral, aparece de forma incidental: nome do
   Ministério consultado, item de lista orçamentária). As **163 linhas restantes** (com termo de aviação na
   ementa) foram revisadas uma a uma.
2. **Falso-positivo recorrente: "rede/infraestrutura aérea" ≠ aviação.** Vários PLs usam "rede aérea" para
   **fiação/postes de energia elétrica e telecomunicações** suspensos (a contraposição é "rede subterrânea"),
   não aeronaves. Batido pelo regex de proximidade por causa de "aérea", mas sem qualquer relação com o
   tema. Reprovados: `CD|PL 5310/2016`, `CD|PL 795/2019`, `CD|PL 3777/2019`, `CD|PL 3220/2019`,
   `CD|PL 2005/2021`, `CD|PL 3988/2024`, `CD|PL 7011/2025`, `CD|PL 7019/2025`, `CD|PL 7024/2025`,
   `CD|PL 1592/2026`.
3. **Padrão de ruído "uso de aeronave oficial (FAB) por autoridade".** Muitos RIC pedem informação sobre
   voos de autoridades (primeira-dama, ministros, membros do STF) em aeronaves da Força Aérea Brasileira —
   é controle de despesa/conduta de agente público, não prestação de serviço ao público em geral. Reprovados:
   `CD|RIC 2322/2016`, `CD|RIC 2422/2016`, `CD|RIC 954/2025`, `CD|RIC 1226/2025`, `CD|RIC 1237/2025`,
   `CD|RIC 1843/2025`, `CD|RIC 3757/2025`, `CD|RIC 999/2026`, `CD|RIC 1000/2026`, `SF|PLS 592/2015`,
   `SF|PL 1533/2025`, `CD|PL 817/2026`, `CD|RIC 3061/2024`, `CD|RIC 1966/2025`, `CD|RIC 7625/2025`,
   `SF|REQ 56/2025`, `CD|RIC 2223/2023`.
4. **Padrão de ruído "outro modal via nome do Ministério".** RIC/PDC endereçados ao "Ministro dos
   Transportes, Portos e Aviação Civil" cujo objeto real é rodovia, ferrovia ou porto (pedágio, obras,
   terminal portuário) — a aviação aparece só no cargo do destinatário. Reprovados: `CD|RIC 2255/2016`,
   `CD|RIC 2285/2016`, `CD|RIC 2489/2016`, `CD|RIC 3128/2017`, `CD|RIC 3166/2017`, `CD|RIC 3362/2018`,
   `CD|RIC 3494/2018`, `CD|RIC 3728/2018`, `CD|RIC 99/2019`, `CD|RIC 2338/2016`, `CD|RIC 1928/2025`,
   `CD|RIC 968/2026`, `CD|RIC 2104/2026`, `SF|PLS 116/2015`, `SF|PDL 752/2019`, `CD|PL 4086/2026`,
   `CD|PL 949/2026`.
5. **Padrão de ruído "sanitário/covid em aeroportos".** RICs sobre procedimento de controle sanitário
   durante a pandemia — tema de saúde pública, não regime de prestação do serviço. Reprovados:
   `CD|RIC 1513/2020`, `CD|RIC 1514/2020`, `CD|RIC 814/2021`, `CD|RIC 815/2021`.
6. **Padrão de ruído "crédito orçamentário extraordinário".** MPVs/MSCs que abrem crédito e citam o
   "Ministério de Portos e Aeroportos" só como um dos destinatários dos recursos, sem qualquer dispositivo
   sobre o serviço. Reprovados: `CD|MPV 1233/2024`, `CD|MPV 1252/2024`, `CD|MPV 1260/2024`,
   `CD|MSC 810/2024`, `CD|MSC 1196/2024`, `CD|MPV 1368/2026`.
7. **Dois achados fora do escopo estrito, aprovados por conexão direta e explícita com o tema**: apesar de
   também remeterem a acidentes/segurança, `SF|REQ 142/2023` e `SF|REQ 69/2023` (audiências públicas) citam
   qualidade dos serviços/direitos do consumidor **explicitamente** na ementa — mantidos aprovados.
8. **Casos de ambiguidade real, decididos pelo lado do recall** (preservar, não descartar por falta de
   informação — HANDOFF §7): `CD|PL 4295/2019` (acrescenta artigo ao Código Brasileiro de Aeronáutica sem
   a ementa descrever o conteúdo do dispositivo) foi **reprovado** por cautela apenas porque não havia
   nenhum elemento textual (ementa vazia de contexto, sem "Explicação da Ementa" preenchida) ligando-o ao
   tema — registrado aqui para eventual revisão futura caso o texto completo seja consultado.
   `CD|RIC 2168/2023` teve ementa genérica ("Requer informações do Ministro...") sem objeto especificado —
   mesmo tratamento.

## Aprovados (72)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|PL 859/2015 | Altera o Código Brasileiro de Aeronáutica para regular a aviação pública. |
| CD|PL 1500/2015 | Obrigatoriedade de informar previamente aos passageiros sobre serviços executados, riscos e atendimento médico em voo — qualidade do serviço. |
| CD|PL 2086/2015 | Altera regime tarifário da prestação de serviço de transporte aéreo regular doméstico — objeto direto do tema. |
| CD|PL 3713/2015 | Acomodação de passageiro obesidade mórbida no serviço de transporte aéreo público doméstico. |
| CD|PL 3975/2015 | Conferência de bagagem no desembarque — regra operacional de serviço ao passageiro. |
| CD|RIC 1407/2015 | Denúncia da Braztoa contra a Azul — questão de qualidade/conduta de serviço de companhia aérea. |
| CD|PL 4761/2016 | Wi-Fi obrigatório em aeronaves — amenidade/qualidade do serviço de bordo. |
| CD|PL 7130/2017 | Reserva de assentos na aquisição de passagens aéreas — condição do serviço ao consumidor. |
| CD|PDC 826/2017 | Susta decreto sobre desestatização de empreendimentos aeroportuários — regime institucional de prestação do serviço. |
| CD|PL 243/2019, CD|PL 1373/2019 | Tarifa especial de passagens (inclusive aéreas) para tratamento de saúde fora de domicílio — regula tarifa/condição do serviço. |
| CD|PL 2273/2019 | Tipifica exploração de táxi aéreo clandestino — regulação de quem pode prestar o serviço. |
| CD|RIC 724/2019, CD|RIC 960/2019, CD|RIC 343/2020, CD|RIC 153/2022, CD|RIC 1210/2026 | Preço/tarifa das passagens aéreas e concorrência no serviço de transporte aéreo. |
| CD|PL 332/2020, CD|PL 373/2020, CD|PL 5041/2025, CD|PL 5203/2025, CD|PL 5231/2025, CD|PL 5255/2025, CD|PL 5271/2025 | Franquia/regras de bagagem no transporte aéreo — direitos do passageiro quanto ao serviço prestado. |
| CD|MPV 925/2020 | Medidas emergenciais para a aviação civil na pandemia — regime amplo do setor, inclui continuidade do serviço. |
| CD|PL 207/2021, CD|PL 1423/2024 | Regras de transporte de animais em aeronaves/veículos de concessionárias — condição de prestação do serviço. |
| CD|PL 4121/2021 | Licitação para concessão patrocinada de empreendimentos aeroportuários no Amazonas. |
| CD|MPV 1089/2021, CN|VET 30/2022 | Reforma ampla do transporte aéreo (Código Aeronáutico, ANAC, CDC) — mesma norma, MPV e veto ao PLV de conversão. |
| CD|PL 2493/2023 | Proíbe overbooking — qualidade/direito do consumidor no serviço aéreo. |
| CD|PL 2690/2023, CD|PL 5453/2023 | Regras de transferência/revenda de bilhete de passagem aérea — condição de acesso ao serviço. |
| CD|PL 4607/2023 | Tempo mínimo gratuito em estacionamentos de aeroportos — condição de serviço sob concessão. |
| CD|PL 4782/2023 | Prazo para emissão de comprovante de compra de passagem aérea/turismo — qualidade do serviço ao consumidor. |
| CD|RIC 1092/2023, CD|RIC 1952/2026 | Programa "Voa, Brasil" (subsídio a rotas regionais) — acesso universal ao serviço aéreo. |
| CD|PL 4246/2024 | Wi-Fi gratuito obrigatório em transporte de passageiros, inclusive aéreo. |
| CD|RIC 3473/2024, CD|RIC 3039/2025, CD|RIC 4905/2025, CD|RIC 1661/2026 | Continuidade/redução de operações de companhias aéreas (Voepass, Latam, Azul) e malha aérea regional — continuidade do serviço. |
| CD|PL 396/2025 | Direitos dos consumidores do setor aéreo (arrependimento, cancelamento, responsabilidade da companhia). |
| CD|PL 1155/2025 | Assentos ampliados para passageiros altos/obesos — condição do serviço. |
| CD|PL 2832/2025 | Exigência de tripulante apto a comunicar em português — qualidade/comunicação do serviço ao passageiro. |
| CD|PL 3607/2025, CD|PL 6953/2025 | Transparência/controle social da atuação da ANAC e relação com companhias aéreas/consumidores. |
| CD|PL 3609/2025 | Destinação de recursos do FNAC para aviação regional — acesso ao serviço na Região Norte. |
| CD|PL 4518/2025 | Proíbe listas restritivas de passageiros por "mau comportamento" — direito de acesso ao serviço. |
| CD|PL 4918/2025 | Institui Tarifa Aérea Nacional de Referência (TANR) — regime tarifário do serviço. |
| CD|PL 5221/2025 | Estrutura obrigatória para desembarque de cargas especiais em aeroportos — condição operacional do serviço. |
| CD|PL 6504/2025 | Autoriza empresas estrangeiras a prestar serviço aéreo doméstico regulado — regime de prestação do serviço. |
| CD|RIC 737/2025 | Novas companhias aéreas no mercado brasileiro — expansão da oferta do serviço. |
| CD|RIC 7715/2025 | Impedimento ilegal de embarque com cão de apoio emocional (Gol) — qualidade/direito do serviço. |
| CD|RIC 7810/2025, CD|RIC 8025/2025, CD|RIC 1677/2026, CD|PL 3703/2026 | Concessão/fiscalização de aeroportos (venda de terminais Motiva/Asur, deficiência operacional em Teresina, contrato de João Pessoa/Campina Grande, indicadores de desempenho) — regime institucional do serviço. |
| CD|PL 1878/2026 | Diretrizes de acessibilidade a pessoas com TEA nos serviços de transporte público, inclusive aviação civil. |
| CD|PL 2385/2026 | Política de proteção humanitária ao passageiro em luto — flexibilização e tarifa humanitária. |
| CD|PL 4509/2026 | Transparência da malha aérea regional (Programa Céu Aberto) — dados operacionais do serviço. |
| CD|RIC 127/2026 | Situação operacional (sistema ILS, interdições) do Aeroporto de São Luís. |
| CD|RIC 1274/2026 | Aceitação de certidão de nascimento digital para embarque de crianças — procedimento de serviço. |
| SF|PLS 2/2015 | Revoga restrição a capital estrangeiro em concessionárias de serviço de transporte aéreo. |
| SF|PLS 219/2015 | Obriga rampas de acesso em embarque/desembarque para PCD nas empresas aéreas. |
| SF|PLS 258/2016 | Institui novo Código Brasileiro de Aeronáutica — reforma ampla do regime do setor. |
| SF|PL 4567/2023 | Regulação da aviação comercial. |
| SF|REQ 142/2023, SF|REQ 69/2023 | Audiências públicas sobre direitos do consumidor, qualidade dos serviços e dificuldades dos passageiros no transporte aéreo — objeto explícito do tema. |
| SF|PL 1612/2026 | Promove conectividade aérea em regiões isoladas/vulneráveis — acesso universal ao serviço. |
| CN|VET 14/2017 | Veto a diretrizes de relicitação de contratos de parceria no setor aeroportuário (entre outros). |
| CN|VET 29/2024 | Veto a lei de modernização do turismo que trata da transferência de empregados da Infraero (regime de prestação do serviço aeroportuário). |

## Reprovados (778)

- **687** reprovados em bloco por ausência de qualquer termo de aviação na ementa (ver observação 1) —
  marcados em `Monitoramento_Piloto_PrestacaodeServicoPublico.xlsx` (`Sinalizado para exclusão
  (curadoria)?` = SIM, motivo compartilhado).
- **91** reprovados na revisão manual das 163 linhas com termo de aviação na ementa — padrões descritos
  nas observações 2 a 6 acima; motivo individual de cada um registrado na mesma planilha (coluna "Motivo
  da sinalização").
