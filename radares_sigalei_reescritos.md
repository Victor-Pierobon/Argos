# Radares Sigalei · ANAC — Reescritos

**Regra aplicada:** cada termo entre `|` aparece literalmente em proposições (1–2 palavras, sem frases-armadilha). O operador `+` funciona como **E (AND)**: blocos extras restringem o resultado. Siglas ambíguas vão entre aspas junto da forma por extenso. Limite de 255 caracteres respeitado no bloco pós-âncora.

**Âncora fixa (prefixo de todo radar):** `(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+`

**Total:** 134 radares

---

## Tabela (parseável por script)

Coluna `Corpo` = tudo que vem **depois** da âncora `+`. Para montar o radar completo: `ANCORA + "+" + Corpo`.

| # | Tema | Corpo (pós-âncora) | Chars |
|---|------|--------------------|-------|
| 1 | APAC | `("APAC" | agente de proteção | proteção da aviação civil | segurança aeroportuária)` | 83 |
| 2 | AVSEC | `("AVSEC" | segurança da aviação | interferência ilícita | inspeção de segurança | detector de metais | embarque armado | Resolução 515 | ato ilícito | segurança aeroportuária)` | 175 |
| 3 | Abertura/Expansão de Mercado — Parte 1 | `(abertura de mercado | mercado aéreo | empresa aérea estrangeira | capital estrangeiro | cabotagem | concorrência aérea | liberalização)` | 136 |
| 4 | Abertura/Expansão de Mercado — Parte 2 | `(céu aberto | quinta liberdade | expansão de mercado | liberdades do ar)` | 72 |
| 5 | Acessibilidade — Parte 1 | `(pessoa com deficiência | "PCD" | "PNAE" | necessidade especial | cão-guia | cão de assistência | suporte emocional | cadeira de rodas | embarque prioritário)` | 158 |
| 6 | Acessibilidade — Parte 2 | `(acessibilidade | espectro autista | "TEA" | obesidade | finger | inclusão | gratuidade)+(aviação | aéreo | aeroporto | aeronave | voo)` | 135 |
| 7 | Acidentes Aéreos — Parte 1 | `(acidente aéreo | acidente aeronáutico | "CENIPA" | queda de avião | queda de aeronave | colisão | incidente aéreo | caixa preta | gravador de voo)` | 147 |
| 8 | Acidentes Aéreos — Parte 2 | `("RBAC 153" | investigação de acidente | prevenção de acidente)+(aviação | aéreo | aeroporto | aeronave | voo)` | 110 |
| 9 | Acordo Aéreo | `(acordo de serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | reciprocidade)+(aviação | aéreo | aeroporto | aeronave | voo)` | 158 |
| 10 | Acordo Comercial | `(acordo comercial | acordo bilateral | tratado | acordo internacional)+(aviação | aéreo | aeroporto | aeronave | voo)` | 117 |
| 11 | Acordo sobre Serviços Aéreos | `(serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | transporte aéreo internacional)` | 118 |
| 12 | Administração Pública | `(administração pública | servidor público | gestão pública | eficiência administrativa)+("ANAC" | aviação | aeronáutica)` | 120 |
| 13 | Aeroclubes | `(aeroclube | aerodesportivo | aviação desportiva | clube aeronáutico | "FNAC")` | 78 |
| 14 | Aeroporto — Parte 1 | `(aeroporto | terminal aeroportuário | infraestrutura aeroportuária | aeroporto regional | "INFRAERO" | aeródromo | pista de pouso | terminal de passageiros)` | 156 |
| 15 | Aeroporto — Parte 2 | `(capacidade aeroportuária | ampliação de aeroporto | reforma de aeroporto | construção de aeroporto | homologação)` | 114 |
| 16 | Aeródromos | `(aeródromo | pista de pouso | heliporto | heliponto | registro de aeródromo | homologação de aeródromo)` | 103 |
| 17 | Agências Reguladoras — Parte 1 | `(agência reguladora | autonomia regulatória | mandato | quarentena | sabatina | independência regulatória | "ANATEL" | "ANEEL" | "ANP")` | 135 |
| 18 | Agências Reguladoras — Parte 2 | `(carreira de regulação | servidor de agência reguladora | cargo de regulação)` | 77 |
| 19 | Audiência Pública | `(audiência pública | consulta pública | participação social | tomada de subsídios)+("ANAC" | aviação | aeronáutica)` | 115 |
| 20 | Autorização Eletrônica de Viagem (AEV) | `("AEV" | autorização eletrônica de viagem | visto eletrônico | "ESTA" | viagem sem visto | menor desacompanhado)` | 112 |
| 21 | Aviação Elétrica (eVTOLs) | `("eVTOL" | aeronave elétrica | carro voador | táxi aéreo | decolagem vertical | mobilidade aérea urbana | "UAM")` | 112 |
| 22 | Aviação Regional — Parte 1 | `(aviação regional | voo regional | aeroporto regional | "RETAR" | subsídio | rota regional | conectividade regional)` | 116 |
| 23 | Aviação Regional — Parte 2 | `(interior do Brasil | fomento | programa de aviação regional | Amazônia | Região Norte | Região Nordeste)+(aviação | aéreo | voo)` | 129 |
| 24 | Aviação agrícola | `(aviação agrícola | aeronave agrícola | pulverização aérea | aplicação aérea | avião agrícola | "RBAC 137" | piloto agrícola)` | 125 |
| 25 | Aviação ilegal | `(aviação ilegal | aeronave clandestina | voo clandestino | táxi aéreo irregular | operação irregular | aeropirataria)` | 117 |
| 26 | Aéreas | `(companhia aérea | empresa aérea | transporte aéreo | operadora aérea | fiscalização de companhia aérea)` | 104 |
| 27 | Bagagem — Parte 1 | `(bagagem | franquia de bagagem | bagagem de mão | despacho de bagagem | extravio de bagagem | excesso de bagagem | Resolução 400)` | 129 |
| 28 | Bagagem — Parte 2 | `(dano à bagagem | peso de bagagem | etiqueta de bagagem | rastreamento de bagagem)` | 82 |
| 29 | Balonismo | `(balonismo | balão | aeróstato | voo de balão)+(aviação | aéreo | tripulado | esporte)` | 86 |
| 30 | CPI | `("CPI" | comissão parlamentar de inquérito)+(aviação | aéreo | companhia aérea | transporte aéreo)` | 98 |
| 31 | CPMI-INSS | `("INSS" | comissão mista | "CPMI" | fraude | previdência)` | 57 |
| 32 | Cabotagem | `(cabotagem | transporte aéreo doméstico | voo doméstico | Amazônia Legal)` | 73 |
| 33 | Cancelamento de voo | `(cancelamento de voo | voo cancelado | reembolso | compensação | assistência material | Resolução 400)` | 102 |
| 34 | Carreira da Regulação | `(carreira de regulação | "EPPGG" | analista de regulação | concurso | servidor)+("ANAC" | agência reguladora)` | 109 |
| 35 | Codeshare | `(codeshare | código compartilhado | voo compartilhado | interline | acordo de interlinhas)` | 90 |
| 36 | Combate a Pedofilia | `(pedofilia | abuso sexual | tráfico de menores | exploração sexual | proteção de criança)+(aeronave | aéreo | aeroporto | voo)` | 126 |
| 37 | Concessões — Parte 1 | `(concessão de aeroporto | concessão aeroportuária | licitação | privatização | relicitação | outorga | "PPP")` | 109 |
| 38 | Concessões — Parte 2 | `(contrato de concessão | leilão de aeroporto | Viracopos | Galeão | Congonhas)` | 78 |
| 39 | Contratação de seguro viagem INTERNACIONAL | `(seguro viagem | seguro viagem internacional | seguro de passageiro)` | 68 |
| 40 | Criação de Programa Especial para regularização de dívidas fiscais | `("PERT" | parcelamento | regularização fiscal | refinanciamento | débito fiscal)+(aviação | companhia aérea | aéreo)` | 116 |
| 41 | Criação de empresa pública | `(empresa pública | empresa estatal | companhia estatal)+(aviação | aeronáutica | aéreo)` | 87 |
| 42 | Criação de subcomissão | `(subcomissão | comissão especial)+(aviação | aéreo | transporte aéreo)` | 70 |
| 43 | Crise humanitária dos Yanomami | `(Yanomami | terra indígena | aeromédico | voo humanitário)+(aviação | aéreo | aeronave | voo)` | 93 |
| 44 | Desembarque de cargas especiais | `(carga especial | carga perigosa | mercadoria perigosa | bateria de lítio | transporte de carga)+(aeronave | aéreo | aeroporto)` | 127 |
| 45 | Direitos do Consumidor | `(direito do consumidor | "CDC" | "PROCON" | indenização | reclamação | Resolução 400)+(aviação | aéreo | companhia aérea | passageiro)` | 134 |
| 46 | Direitos do Passageiro | `(direitos do passageiro | Resolução 400 | assistência material | atraso de voo | overbooking | reacomodação | indenização)` | 122 |
| 47 | Drones — Parte 1 | `(drone | "VANT" | "ARP" | "RPAS" | aeronave remotamente pilotada | aeromodelo | registro de drone)` | 98 |
| 48 | Drones — Parte 2 | `(operação de drone | e-conspicuidade | "UTM" | tráfego de drone | contra-drone)` | 79 |
| 49 | Efeito Estufa | `(emissão de carbono | descarbonização | compensação de carbono | "CORSIA" | emissão de CO2 | pegada de carbono)+(aviação | aéreo | aeronave | voo)` | 146 |
| 50 | Embarque Armado | `(embarque armado | policial armado | arma de fogo a bordo | sky marshal | porte de arma)+(aeronave | aéreo | voo | aviação)` | 123 |
| 51 | Embraer | `(Embraer | indústria aeronáutica | fabricante de aeronave | "E-jets")` | 69 |
| 52 | Embratur | `(Embratur)+(aviação | aéreo | turismo | voo)` | 44 |
| 53 | Empresas aéreas | `(companhia aérea | empresa de aviação | transportadora aérea | "LATAM" | "GOL" | "Azul" | "VOEPASS" | falência | intervenção)` | 125 |
| 54 | Enchentes no RS | `(enchentes | Rio Grande do Sul | desastre natural | calamidade pública | alagamento)+(aeroporto | aviação | aéreo | voo)` | 120 |
| 55 | FNAC | `("FNAC" | Fundo Nacional da Aviação Civil | fundo aeronáutico)` | 62 |
| 56 | FUNGETUR | `("FUNGETUR" | fundo de turismo)+(aviação | aéreo | turismo)` | 59 |
| 57 | Fadiga | `(fadiga | jornada de trabalho | hora de voo | descanso | "RBAC 117" | tempo de voo)+(tripulação | tripulante | aeronauta | piloto)` | 130 |
| 58 | Fingers | `(finger | ponte de embarque | manga de embarque)+(aeroporto | aeronave | aéreo)` | 79 |
| 59 | Fiscalização | `(fiscalização | auditoria | inspeção | certificação | auto de infração | multa | poder de polícia)+("ANAC" | aviação | aéreo | aeronave)` | 136 |
| 60 | Gratuidade | `(gratuidade | passagem gratuita | isenção de tarifa | passe livre | passagem grátis | tarifa zero)+(aéreo | aviação | voo | passagem aérea)` | 139 |
| 61 | Homenagens | `(moção de aplauso | moção de louvor | homenagem | voto de aplauso | solenidade)+(aviação | aeronáutica | aéreo | "ANAC")` | 120 |
| 62 | INFRAERO | `("INFRAERO" | Empresa Brasileira de Infraestrutura Aeroportuária)` | 65 |
| 63 | IPVA de aeronaves | `("IPVA" | imposto sobre aeronave | tributação de aeronave | propriedade de aeronave)+(aeronave | helicóptero | avião | aéreo)` | 125 |
| 64 | Indicação de Diretor | `(indicação de diretor | nomeação | sabatina | diretoria | presidente)+("ANAC" | agência reguladora)` | 99 |
| 65 | Infraestrutura | `(infraestrutura aeroportuária | infraestrutura aeronáutica | investimento | obra | ampliação de terminal)+(aeroporto | aviação | aeronáutico | aéreo)` | 149 |
| 66 | Instalações Aeroportuárias | `(instalação aeroportuária | terminal de passageiros | saguão | área restrita | pátio de aeronaves | torre de controle | sala VIP)+(aeroporto | aeronave)` | 152 |
| 67 | Instituição de Protocolo Nacional de Controle de Aeronaves de Alto Risco Estratégico (PNCAARE) | `("PNCAARE" | alto risco estratégico | aeronave suspeita | interceptação | risco à segurança nacional)+(aeronave | aéreo | voo)` | 126 |
| 68 | Isenção das taxas de pouso, taxa de permanência e taxa de pátio | `(taxa de pouso | taxa de permanência | taxa de pátio | tarifa aeroportuária | isenção de tarifa)+(aeroporto | aeronave | aéreo)` | 127 |
| 69 | Isenções e incentivos fiscais - CIAS AÉREAS | `(isenção fiscal | incentivo fiscal | desoneração | benefício fiscal | "PERSE" | ICMS | PIS | COFINS)+(companhia aérea | aviação | aéreo | querosene)` | 148 |
| 70 | LAI | `(Lei de Acesso à Informação | "LAI" | transparência | dados abertos)+("ANAC" | aviação | aéreo)` | 95 |
| 71 | Lei Ingride Guimarães | `(Ingride Guimarães | proteção da mulher | violência | assédio)+(aeronave | aéreo | voo | aviação)` | 97 |
| 72 | Low Cost | `(low cost | baixo custo | tarifa básica | tarifa basic | ultra low cost)+(aérea | aviação | companhia aérea | voo)` | 114 |
| 73 | Manutenção de Aeroclubes | `(aeroclube | manutenção de aeroclube | apoio a aeroclube | aviação desportiva)` | 78 |
| 74 | Marcação de assento — Parte 1 | `(marcação de assento | seleção de assento | cobrança de assento | assento preferencial | escolha de assento | assento família)` | 126 |
| 75 | Marcação de assento — Parte 2 | `(venda de assento | assento de emergência | criança ao lado | assento infantil)+(aeronave | avião | voo | aéreo)` | 112 |
| 76 | Operação Rastreio | `(operação rastreio | rastreamento de aeronave | operação policial)+(aeroporto | aeronave | aéreo | tráfico)` | 107 |
| 77 | Organização de grandes eventos | `(grandes eventos | Copa do Mundo | Olimpíadas | "COP30" | evento internacional)+(aviação | aeroporto | aéreo | voo)` | 115 |
| 78 | Orçamento | `(orçamento | "LOA" | "PPA" | dotação orçamentária | contingenciamento | corte de orçamento)+("ANAC" | aviação civil | aéreo)` | 124 |
| 79 | PATEN | `("PATEN" | programa de atenção especial | passageiro com necessidade especial)` | 78 |
| 80 | PERSE | `("PERSE" | programa emergencial | setor de eventos | benefício fiscal)+(aviação | turismo | aéreo)` | 98 |
| 81 | PPA 2024/2027 | `("PPA" | plano plurianual | plano plurianual 2024)+(aviação | transporte aéreo | aeronáutica)` | 93 |
| 82 | PROCON | `("PROCON" | reclamação | defesa do consumidor | denúncia)+(companhia aérea | aviação | aéreo | voo)` | 99 |
| 83 | Paraquedismo | `(paraquedismo | salto de paraquedas | paraquedas | escola de paraquedismo)` | 74 |
| 84 | Passageiro indisciplinado | `(passageiro indisciplinado | passageiro perturbador | comportamento inadequado | passageiro agressivo | expulsão | proibição de embarque)` | 137 |
| 85 | Passagem Aérea — Parte 1 | `(passagem aérea | bilhete aéreo | tarifa aérea | remarcação | reembolso | no-show | multa de remarcação)` | 104 |
| 86 | Passagem Aérea — Parte 2 | `(câmbio de passagem | transferência de bilhete | alteração de voo | preço de passagem)` | 86 |
| 87 | Perda de bem | `(perda de bagagem | extravio de carga | bem perdido | responsabilidade)+(aeronave | aeroporto | aéreo)` | 102 |
| 88 | Pessoas desaparecidas | `(pessoa desaparecida | desaparecimento | banco de dados de desaparecidos)+(aeroporto | aeronave | aéreo)` | 104 |
| 89 | Plano de trabalho do MPOR | `(Ministério de Portos e Aeroportos | "MPOR" | plano de trabalho | meta)` | 71 |
| 90 | Pouso da aeronave estrangeira | `(aeronave estrangeira | aeronave sancionada | pouso irregular | sobrevoo | aeronave russa)` | 90 |
| 91 | Pouso e decolagem na Amazônia Legal | `(Amazônia Legal | Amazônia | Região Norte | pista no interior | conectividade)+(pouso | aviação | aeroporto | voo)` | 114 |
| 92 | Prestação de Serviço Público | `(serviço público | serviço essencial | qualidade do serviço)+(transporte aéreo | aviação | aeroporto | aéreo)` | 109 |
| 93 | Processos Judiciais | `(ação judicial | processo judicial | litígio | decisão judicial | tutela)+("ANAC" | aviação | companhia aérea | aeronave)` | 121 |
| 94 | Programa VOA BRASIL | `(Voa Brasil | passagem para baixa renda | tarifa social | democratização | "BPC")+(aéreo | aviação | passagem aérea | voo)` | 122 |
| 95 | Programa de Fidelidade/Milhagem | `(programa de fidelidade | milhagem | milhas aéreas | pontos | Smiles | TudoAzul | Latam Pass | expiração de milhas)` | 115 |
| 96 | Proibição de celulares para funcionários | `(celular de funcionário | proibição de celular | dispositivo eletrônico)+(aeroporto | torre de controle | aeronave | aviação)` | 125 |
| 97 | Proteção à Mulher | `(proteção da mulher | assédio sexual | violência contra a mulher | feminicídio | assento para mulher)+(aeronave | aéreo | voo | aviação)` | 136 |
| 98 | Quantitativo de pessoal ANAC | `(quadro de pessoal | concurso público | servidores | déficit de pessoal | força de trabalho)+("ANAC")` | 101 |
| 99 | Querosene de Aviação (QAV) | `(querosene de aviação | "QAV" | combustível de aviação | abastecimento | into-plane | subsídio ao combustível)` | 110 |
| 100 | RBAC 153 e 154 | `("RBAC 153" | "RBAC 154" | regulamento de aeródromo | norma de aeroporto)` | 73 |
| 101 | Reforma Tributária | `(reforma tributária | "IVA" | "CBS" | "IBS" | tributação)+(aviação | setor aéreo | aéreo | companhia aérea)` | 107 |
| 102 | Registro de Aeronave | `(registro de aeronave | matrícula de aeronave | "RAB" | transferência de aeronave | certificado de matrícula)` | 109 |
| 103 | Regulamentação de profissão — Parte 1 | `(aeronauta | piloto | licença | certificado de habilitação | "CHT" | mecânico aeronáutico | controlador de tráfego)` | 115 |
| 104 | Regulamentação de profissão — Parte 2 | `(instrutor de voo | habilitação | regulamentação de profissão)+(aviação | aeronáutico | aéreo)` | 94 |
| 105 | Regulamentação de profissão de Aeronauta; Cabotagem | `(aeronauta | tripulante | regulamentação de aeronauta | profissão de aeronauta)` | 79 |
| 106 | Regulação | `(regulação | norma | resolução | marco regulatório | política regulatória)+("ANAC" | aviação | aéreo | aeronáutico)` | 115 |
| 107 | Resolução 400 | `(Resolução 400 | Resolução ANAC 400 | direitos do passageiro | norma de passageiro)` | 83 |
| 108 | SAF - Combustíveis do Futuro | `("SAF" | combustível sustentável | sustainable aviation fuel | biocombustível | "QAV" sustentável | ProBioQAV | combustível renovável)` | 134 |
| 109 | Segurança Operacional — Parte 1 | `(segurança operacional | safety management | "SMS" | "RBAC 119" | cultura de segurança | prevenção de acidente)+(aviação | aéreo | aeronáutico)` | 143 |
| 110 | Segurança Operacional — Parte 2 | `(fadiga | meteorologia | análise de risco)+(segurança operacional | aviação | voo)` | 82 |
| 111 | Segurança de Voo | `(segurança de voo | segurança aeronáutica | risco de colisão | "TCAS" | "ILS" | alerta de tráfego)` | 98 |
| 112 | Segurança do Aeroporto | `(segurança aeroportuária | controle de acesso | perímetro de segurança | vigilância | polícia federal)+(aeroporto | terminal | aéreo)` | 133 |
| 113 | Serviço de Turismo | `(turismo | pacote turístico | charter | voo fretado | serviço turístico)+(aéreo | aviação | avião | voo)` | 104 |
| 114 | Serviços aéreos | `(serviços aéreos | transporte aéreo regular | voo regular | "HOTRAN" | autorização de serviço aéreo | rota aérea | "CONAC")` | 123 |
| 115 | Sistema de Segurança e Controle do transporte aéreo | `(controle de tráfego aéreo | "SISCEAB" | "DECEA" | controle do espaço aéreo | radar aeronáutico | gestão de tráfego aéreo)` | 122 |
| 116 | Slots | `(slot | slot aeroportuário | distribuição de slot | coordenação horária | banco de horas)+(aeroporto | Congonhas | Guarulhos | aéreo)` | 133 |
| 117 | Sustentabilidade | `(sustentabilidade | meio ambiente | pegada de carbono | aviação verde | emissão | ruído)+(aviação | aeroporto | aeronave | aéreo)` | 129 |
| 118 | Sustentabilidade/Tarifas/taxas | `(taxa ambiental | contribuição climática | tarifa de sustentabilidade)+(aviação | aéreo | aeroporto | voo)` | 106 |
| 119 | TEA | `("TEA" | transtorno do espectro autista | autista)+(aviação | aéreo | aeroporto | voo | passageiro | sala multissensorial | gratuidade | acompanhante)` | 150 |
| 120 | TFAC | `("TFAC" | taxa de fiscalização | contribuição)+(aviação civil | "ANAC" | aéreo)` | 79 |
| 121 | Tarifa Aeroportuária | `(tarifa aeroportuária | taxa aeroportuária | tarifa de pouso | tarifa de embarque | tarifa de uso | tarifa de armazenagem)` | 122 |
| 122 | Tarifa Emergencial | `(tarifa emergencial | preço máximo | teto tarifário | controle de preço)+(aéreo | aviação | passagem | voo)` | 107 |
| 123 | Tarifas/Taxas | `(tarifa aérea | taxa de aviação | tarifação | transparência tarifária | cobrança adicional | abuso tarifário)+(aéreo | aviação | voo | companhia aérea)` | 151 |
| 124 | Transporte de pets — Parte 1 | `(transporte de animal | pet no avião | animal de estimação | porão | cabine | cão-guia)+(aeronave | aéreo | voo | avião)` | 120 |
| 125 | Transporte de pets — Parte 2 | `(suporte emocional | bem-estar animal | "PNAE")+(aeronave | aéreo | voo | transporte animal)` | 92 |
| 126 | Tripulação estrangeira (emergência ou calamidade pública) | `(tripulação estrangeira | piloto estrangeiro | tripulante estrangeiro | calamidade)+(aviação | aéreo | voo | aeronave)` | 118 |
| 127 | Tromboembolismo | `(tromboembolismo | trombose venosa | "TVP" | trombose)+(voo | aéreo | passageiro | avião)` | 89 |
| 128 | Turismo | `(turismo | fomento ao turismo | destino turístico | conectividade | turismo doméstico)+(aéreo | aviação | avião | voo)` | 118 |
| 129 | Táxi aéreo | `(táxi aéreo | aerotáxi | operador de táxi aéreo | táxi aéreo clandestino)` | 73 |
| 130 | VOEPASS | `("VOEPASS" | Voe Pass | "ATR72" | Vinhedo | queda de avião | acidente)` | 70 |
| 131 | Viagem de autoridade | `(viagem oficial | aeronave oficial | passagem de autoridade | milhas de servidor)+(aéreo | aviação | avião | governo)` | 117 |
| 132 | Visita Técnica | `(visita técnica | diligência externa | visita parlamentar | inspeção parlamentar)+(aviação | aeroporto | companhia aérea | aéreo)` | 129 |
| 133 | Voo Livre | `(voo livre | asa delta | parapente | paraglider | esporte aéreo)` | 64 |
| 134 | Cobrança de tarifas de armazenagem, remoção e capatazia sobre cargas | `(tarifa de armazenagem | capatazia | remoção de carga | taxa de armazenagem | terminal de carga)+(aeroporto | aéreo | importação | aeronave)` | 140 |

> Observação: na tabela acima os pipes `|` dentro da coluna Corpo estão dentro de crase (código), então o conteúdo é o texto real do radar — copie de dentro das crases.

---

## Radares completos — um por linha (formato para script)

Cada linha: `TEMA<TAB>RADAR_COMPLETO`. Basta ler linha a linha e dar split por tab.

```tsv
tema	radar_completo
APAC	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("APAC" | agente de proteção | proteção da aviação civil | segurança aeroportuária)
AVSEC	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("AVSEC" | segurança da aviação | interferência ilícita | inspeção de segurança | detector de metais | embarque armado | Resolução 515 | ato ilícito | segurança aeroportuária)
Abertura/Expansão de Mercado — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(abertura de mercado | mercado aéreo | empresa aérea estrangeira | capital estrangeiro | cabotagem | concorrência aérea | liberalização)
Abertura/Expansão de Mercado — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(céu aberto | quinta liberdade | expansão de mercado | liberdades do ar)
Acessibilidade — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pessoa com deficiência | "PCD" | "PNAE" | necessidade especial | cão-guia | cão de assistência | suporte emocional | cadeira de rodas | embarque prioritário)
Acessibilidade — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acessibilidade | espectro autista | "TEA" | obesidade | finger | inclusão | gratuidade)+(aviação | aéreo | aeroporto | aeronave | voo)
Acidentes Aéreos — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acidente aéreo | acidente aeronáutico | "CENIPA" | queda de avião | queda de aeronave | colisão | incidente aéreo | caixa preta | gravador de voo)
Acidentes Aéreos — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("RBAC 153" | investigação de acidente | prevenção de acidente)+(aviação | aéreo | aeroporto | aeronave | voo)
Acordo Aéreo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acordo de serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | reciprocidade)+(aviação | aéreo | aeroporto | aeronave | voo)
Acordo Comercial	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acordo comercial | acordo bilateral | tratado | acordo internacional)+(aviação | aéreo | aeroporto | aeronave | voo)
Acordo sobre Serviços Aéreos	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | transporte aéreo internacional)
Administração Pública	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(administração pública | servidor público | gestão pública | eficiência administrativa)+("ANAC" | aviação | aeronáutica)
Aeroclubes	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroclube | aerodesportivo | aviação desportiva | clube aeronáutico | "FNAC")
Aeroporto — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroporto | terminal aeroportuário | infraestrutura aeroportuária | aeroporto regional | "INFRAERO" | aeródromo | pista de pouso | terminal de passageiros)
Aeroporto — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(capacidade aeroportuária | ampliação de aeroporto | reforma de aeroporto | construção de aeroporto | homologação)
Aeródromos	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeródromo | pista de pouso | heliporto | heliponto | registro de aeródromo | homologação de aeródromo)
Agências Reguladoras — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(agência reguladora | autonomia regulatória | mandato | quarentena | sabatina | independência regulatória | "ANATEL" | "ANEEL" | "ANP")
Agências Reguladoras — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carreira de regulação | servidor de agência reguladora | cargo de regulação)
Audiência Pública	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(audiência pública | consulta pública | participação social | tomada de subsídios)+("ANAC" | aviação | aeronáutica)
Autorização Eletrônica de Viagem (AEV)	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("AEV" | autorização eletrônica de viagem | visto eletrônico | "ESTA" | viagem sem visto | menor desacompanhado)
Aviação Elétrica (eVTOLs)	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("eVTOL" | aeronave elétrica | carro voador | táxi aéreo | decolagem vertical | mobilidade aérea urbana | "UAM")
Aviação Regional — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação regional | voo regional | aeroporto regional | "RETAR" | subsídio | rota regional | conectividade regional)
Aviação Regional — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(interior do Brasil | fomento | programa de aviação regional | Amazônia | Região Norte | Região Nordeste)+(aviação | aéreo | voo)
Aviação agrícola	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação agrícola | aeronave agrícola | pulverização aérea | aplicação aérea | avião agrícola | "RBAC 137" | piloto agrícola)
Aviação ilegal	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação ilegal | aeronave clandestina | voo clandestino | táxi aéreo irregular | operação irregular | aeropirataria)
Aéreas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(companhia aérea | empresa aérea | transporte aéreo | operadora aérea | fiscalização de companhia aérea)
Bagagem — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(bagagem | franquia de bagagem | bagagem de mão | despacho de bagagem | extravio de bagagem | excesso de bagagem | Resolução 400)
Bagagem — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(dano à bagagem | peso de bagagem | etiqueta de bagagem | rastreamento de bagagem)
Balonismo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(balonismo | balão | aeróstato | voo de balão)+(aviação | aéreo | tripulado | esporte)
CPI	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("CPI" | comissão parlamentar de inquérito)+(aviação | aéreo | companhia aérea | transporte aéreo)
CPMI-INSS	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("INSS" | comissão mista | "CPMI" | fraude | previdência)
Cabotagem	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(cabotagem | transporte aéreo doméstico | voo doméstico | Amazônia Legal)
Cancelamento de voo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(cancelamento de voo | voo cancelado | reembolso | compensação | assistência material | Resolução 400)
Carreira da Regulação	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carreira de regulação | "EPPGG" | analista de regulação | concurso | servidor)+("ANAC" | agência reguladora)
Codeshare	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(codeshare | código compartilhado | voo compartilhado | interline | acordo de interlinhas)
Combate a Pedofilia	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pedofilia | abuso sexual | tráfico de menores | exploração sexual | proteção de criança)+(aeronave | aéreo | aeroporto | voo)
Concessões — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(concessão de aeroporto | concessão aeroportuária | licitação | privatização | relicitação | outorga | "PPP")
Concessões — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(contrato de concessão | leilão de aeroporto | Viracopos | Galeão | Congonhas)
Contratação de seguro viagem INTERNACIONAL	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(seguro viagem | seguro viagem internacional | seguro de passageiro)
Criação de Programa Especial para regularização de dívidas fiscais	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PERT" | parcelamento | regularização fiscal | refinanciamento | débito fiscal)+(aviação | companhia aérea | aéreo)
Criação de empresa pública	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(empresa pública | empresa estatal | companhia estatal)+(aviação | aeronáutica | aéreo)
Criação de subcomissão	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(subcomissão | comissão especial)+(aviação | aéreo | transporte aéreo)
Crise humanitária dos Yanomami	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Yanomami | terra indígena | aeromédico | voo humanitário)+(aviação | aéreo | aeronave | voo)
Desembarque de cargas especiais	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carga especial | carga perigosa | mercadoria perigosa | bateria de lítio | transporte de carga)+(aeronave | aéreo | aeroporto)
Direitos do Consumidor	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(direito do consumidor | "CDC" | "PROCON" | indenização | reclamação | Resolução 400)+(aviação | aéreo | companhia aérea | passageiro)
Direitos do Passageiro	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(direitos do passageiro | Resolução 400 | assistência material | atraso de voo | overbooking | reacomodação | indenização)
Drones — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(drone | "VANT" | "ARP" | "RPAS" | aeronave remotamente pilotada | aeromodelo | registro de drone)
Drones — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(operação de drone | e-conspicuidade | "UTM" | tráfego de drone | contra-drone)
Efeito Estufa	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(emissão de carbono | descarbonização | compensação de carbono | "CORSIA" | emissão de CO2 | pegada de carbono)+(aviação | aéreo | aeronave | voo)
Embarque Armado	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(embarque armado | policial armado | arma de fogo a bordo | sky marshal | porte de arma)+(aeronave | aéreo | voo | aviação)
Embraer	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Embraer | indústria aeronáutica | fabricante de aeronave | "E-jets")
Embratur	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Embratur)+(aviação | aéreo | turismo | voo)
Empresas aéreas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(companhia aérea | empresa de aviação | transportadora aérea | "LATAM" | "GOL" | "Azul" | "VOEPASS" | falência | intervenção)
Enchentes no RS	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(enchentes | Rio Grande do Sul | desastre natural | calamidade pública | alagamento)+(aeroporto | aviação | aéreo | voo)
FNAC	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("FNAC" | Fundo Nacional da Aviação Civil | fundo aeronáutico)
FUNGETUR	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("FUNGETUR" | fundo de turismo)+(aviação | aéreo | turismo)
Fadiga	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fadiga | jornada de trabalho | hora de voo | descanso | "RBAC 117" | tempo de voo)+(tripulação | tripulante | aeronauta | piloto)
Fingers	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(finger | ponte de embarque | manga de embarque)+(aeroporto | aeronave | aéreo)
Fiscalização	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fiscalização | auditoria | inspeção | certificação | auto de infração | multa | poder de polícia)+("ANAC" | aviação | aéreo | aeronave)
Gratuidade	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(gratuidade | passagem gratuita | isenção de tarifa | passe livre | passagem grátis | tarifa zero)+(aéreo | aviação | voo | passagem aérea)
Homenagens	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(moção de aplauso | moção de louvor | homenagem | voto de aplauso | solenidade)+(aviação | aeronáutica | aéreo | "ANAC")
INFRAERO	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("INFRAERO" | Empresa Brasileira de Infraestrutura Aeroportuária)
IPVA de aeronaves	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("IPVA" | imposto sobre aeronave | tributação de aeronave | propriedade de aeronave)+(aeronave | helicóptero | avião | aéreo)
Indicação de Diretor	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(indicação de diretor | nomeação | sabatina | diretoria | presidente)+("ANAC" | agência reguladora)
Infraestrutura	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(infraestrutura aeroportuária | infraestrutura aeronáutica | investimento | obra | ampliação de terminal)+(aeroporto | aviação | aeronáutico | aéreo)
Instalações Aeroportuárias	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(instalação aeroportuária | terminal de passageiros | saguão | área restrita | pátio de aeronaves | torre de controle | sala VIP)+(aeroporto | aeronave)
Instituição de Protocolo Nacional de Controle de Aeronaves de Alto Risco Estratégico (PNCAARE)	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PNCAARE" | alto risco estratégico | aeronave suspeita | interceptação | risco à segurança nacional)+(aeronave | aéreo | voo)
Isenção das taxas de pouso, taxa de permanência e taxa de pátio	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(taxa de pouso | taxa de permanência | taxa de pátio | tarifa aeroportuária | isenção de tarifa)+(aeroporto | aeronave | aéreo)
Isenções e incentivos fiscais - CIAS AÉREAS	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(isenção fiscal | incentivo fiscal | desoneração | benefício fiscal | "PERSE" | ICMS | PIS | COFINS)+(companhia aérea | aviação | aéreo | querosene)
LAI	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Lei de Acesso à Informação | "LAI" | transparência | dados abertos)+("ANAC" | aviação | aéreo)
Lei Ingride Guimarães	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Ingride Guimarães | proteção da mulher | violência | assédio)+(aeronave | aéreo | voo | aviação)
Low Cost	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(low cost | baixo custo | tarifa básica | tarifa basic | ultra low cost)+(aérea | aviação | companhia aérea | voo)
Manutenção de Aeroclubes	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroclube | manutenção de aeroclube | apoio a aeroclube | aviação desportiva)
Marcação de assento — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(marcação de assento | seleção de assento | cobrança de assento | assento preferencial | escolha de assento | assento família)
Marcação de assento — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(venda de assento | assento de emergência | criança ao lado | assento infantil)+(aeronave | avião | voo | aéreo)
Operação Rastreio	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(operação rastreio | rastreamento de aeronave | operação policial)+(aeroporto | aeronave | aéreo | tráfico)
Organização de grandes eventos	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(grandes eventos | Copa do Mundo | Olimpíadas | "COP30" | evento internacional)+(aviação | aeroporto | aéreo | voo)
Orçamento	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(orçamento | "LOA" | "PPA" | dotação orçamentária | contingenciamento | corte de orçamento)+("ANAC" | aviação civil | aéreo)
PATEN	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PATEN" | programa de atenção especial | passageiro com necessidade especial)
PERSE	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PERSE" | programa emergencial | setor de eventos | benefício fiscal)+(aviação | turismo | aéreo)
PPA 2024/2027	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PPA" | plano plurianual | plano plurianual 2024)+(aviação | transporte aéreo | aeronáutica)
PROCON	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PROCON" | reclamação | defesa do consumidor | denúncia)+(companhia aérea | aviação | aéreo | voo)
Paraquedismo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(paraquedismo | salto de paraquedas | paraquedas | escola de paraquedismo)
Passageiro indisciplinado	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(passageiro indisciplinado | passageiro perturbador | comportamento inadequado | passageiro agressivo | expulsão | proibição de embarque)
Passagem Aérea — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(passagem aérea | bilhete aéreo | tarifa aérea | remarcação | reembolso | no-show | multa de remarcação)
Passagem Aérea — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(câmbio de passagem | transferência de bilhete | alteração de voo | preço de passagem)
Perda de bem	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(perda de bagagem | extravio de carga | bem perdido | responsabilidade)+(aeronave | aeroporto | aéreo)
Pessoas desaparecidas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pessoa desaparecida | desaparecimento | banco de dados de desaparecidos)+(aeroporto | aeronave | aéreo)
Plano de trabalho do MPOR	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Ministério de Portos e Aeroportos | "MPOR" | plano de trabalho | meta)
Pouso da aeronave estrangeira	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronave estrangeira | aeronave sancionada | pouso irregular | sobrevoo | aeronave russa)
Pouso e decolagem na Amazônia Legal	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Amazônia Legal | Amazônia | Região Norte | pista no interior | conectividade)+(pouso | aviação | aeroporto | voo)
Prestação de Serviço Público	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviço público | serviço essencial | qualidade do serviço)+(transporte aéreo | aviação | aeroporto | aéreo)
Processos Judiciais	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(ação judicial | processo judicial | litígio | decisão judicial | tutela)+("ANAC" | aviação | companhia aérea | aeronave)
Programa VOA BRASIL	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Voa Brasil | passagem para baixa renda | tarifa social | democratização | "BPC")+(aéreo | aviação | passagem aérea | voo)
Programa de Fidelidade/Milhagem	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(programa de fidelidade | milhagem | milhas aéreas | pontos | Smiles | TudoAzul | Latam Pass | expiração de milhas)
Proibição de celulares para funcionários	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(celular de funcionário | proibição de celular | dispositivo eletrônico)+(aeroporto | torre de controle | aeronave | aviação)
Proteção à Mulher	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(proteção da mulher | assédio sexual | violência contra a mulher | feminicídio | assento para mulher)+(aeronave | aéreo | voo | aviação)
Quantitativo de pessoal ANAC	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(quadro de pessoal | concurso público | servidores | déficit de pessoal | força de trabalho)+("ANAC")
Querosene de Aviação (QAV)	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(querosene de aviação | "QAV" | combustível de aviação | abastecimento | into-plane | subsídio ao combustível)
RBAC 153 e 154	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("RBAC 153" | "RBAC 154" | regulamento de aeródromo | norma de aeroporto)
Reforma Tributária	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(reforma tributária | "IVA" | "CBS" | "IBS" | tributação)+(aviação | setor aéreo | aéreo | companhia aérea)
Registro de Aeronave	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(registro de aeronave | matrícula de aeronave | "RAB" | transferência de aeronave | certificado de matrícula)
Regulamentação de profissão — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronauta | piloto | licença | certificado de habilitação | "CHT" | mecânico aeronáutico | controlador de tráfego)
Regulamentação de profissão — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(instrutor de voo | habilitação | regulamentação de profissão)+(aviação | aeronáutico | aéreo)
Regulamentação de profissão de Aeronauta; Cabotagem	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronauta | tripulante | regulamentação de aeronauta | profissão de aeronauta)
Regulação	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(regulação | norma | resolução | marco regulatório | política regulatória)+("ANAC" | aviação | aéreo | aeronáutico)
Resolução 400	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Resolução 400 | Resolução ANAC 400 | direitos do passageiro | norma de passageiro)
SAF - Combustíveis do Futuro	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("SAF" | combustível sustentável | sustainable aviation fuel | biocombustível | "QAV" sustentável | ProBioQAV | combustível renovável)
Segurança Operacional — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança operacional | safety management | "SMS" | "RBAC 119" | cultura de segurança | prevenção de acidente)+(aviação | aéreo | aeronáutico)
Segurança Operacional — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fadiga | meteorologia | análise de risco)+(segurança operacional | aviação | voo)
Segurança de Voo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança de voo | segurança aeronáutica | risco de colisão | "TCAS" | "ILS" | alerta de tráfego)
Segurança do Aeroporto	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança aeroportuária | controle de acesso | perímetro de segurança | vigilância | polícia federal)+(aeroporto | terminal | aéreo)
Serviço de Turismo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(turismo | pacote turístico | charter | voo fretado | serviço turístico)+(aéreo | aviação | avião | voo)
Serviços aéreos	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviços aéreos | transporte aéreo regular | voo regular | "HOTRAN" | autorização de serviço aéreo | rota aérea | "CONAC")
Sistema de Segurança e Controle do transporte aéreo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(controle de tráfego aéreo | "SISCEAB" | "DECEA" | controle do espaço aéreo | radar aeronáutico | gestão de tráfego aéreo)
Slots	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(slot | slot aeroportuário | distribuição de slot | coordenação horária | banco de horas)+(aeroporto | Congonhas | Guarulhos | aéreo)
Sustentabilidade	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(sustentabilidade | meio ambiente | pegada de carbono | aviação verde | emissão | ruído)+(aviação | aeroporto | aeronave | aéreo)
Sustentabilidade/Tarifas/taxas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(taxa ambiental | contribuição climática | tarifa de sustentabilidade)+(aviação | aéreo | aeroporto | voo)
TEA	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("TEA" | transtorno do espectro autista | autista)+(aviação | aéreo | aeroporto | voo | passageiro | sala multissensorial | gratuidade | acompanhante)
TFAC	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("TFAC" | taxa de fiscalização | contribuição)+(aviação civil | "ANAC" | aéreo)
Tarifa Aeroportuária	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa aeroportuária | taxa aeroportuária | tarifa de pouso | tarifa de embarque | tarifa de uso | tarifa de armazenagem)
Tarifa Emergencial	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa emergencial | preço máximo | teto tarifário | controle de preço)+(aéreo | aviação | passagem | voo)
Tarifas/Taxas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa aérea | taxa de aviação | tarifação | transparência tarifária | cobrança adicional | abuso tarifário)+(aéreo | aviação | voo | companhia aérea)
Transporte de pets — Parte 1	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(transporte de animal | pet no avião | animal de estimação | porão | cabine | cão-guia)+(aeronave | aéreo | voo | avião)
Transporte de pets — Parte 2	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(suporte emocional | bem-estar animal | "PNAE")+(aeronave | aéreo | voo | transporte animal)
Tripulação estrangeira (emergência ou calamidade pública)	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tripulação estrangeira | piloto estrangeiro | tripulante estrangeiro | calamidade)+(aviação | aéreo | voo | aeronave)
Tromboembolismo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tromboembolismo | trombose venosa | "TVP" | trombose)+(voo | aéreo | passageiro | avião)
Turismo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(turismo | fomento ao turismo | destino turístico | conectividade | turismo doméstico)+(aéreo | aviação | avião | voo)
Táxi aéreo	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(táxi aéreo | aerotáxi | operador de táxi aéreo | táxi aéreo clandestino)
VOEPASS	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("VOEPASS" | Voe Pass | "ATR72" | Vinhedo | queda de avião | acidente)
Viagem de autoridade	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(viagem oficial | aeronave oficial | passagem de autoridade | milhas de servidor)+(aéreo | aviação | avião | governo)
Visita Técnica	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(visita técnica | diligência externa | visita parlamentar | inspeção parlamentar)+(aviação | aeroporto | companhia aérea | aéreo)
Voo Livre	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(voo livre | asa delta | parapente | paraglider | esporte aéreo)
Cobrança de tarifas de armazenagem, remoção e capatazia sobre cargas	(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa de armazenagem | capatazia | remoção de carga | taxa de armazenagem | terminal de carga)+(aeroporto | aéreo | importação | aeronave)
```

---

## Radares (um por seção, legível)

### APAC

_83 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("APAC" | agente de proteção | proteção da aviação civil | segurança aeroportuária)
```

### AVSEC

_175 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("AVSEC" | segurança da aviação | interferência ilícita | inspeção de segurança | detector de metais | embarque armado | Resolução 515 | ato ilícito | segurança aeroportuária)
```

### Abertura/Expansão de Mercado — Parte 1

_136 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(abertura de mercado | mercado aéreo | empresa aérea estrangeira | capital estrangeiro | cabotagem | concorrência aérea | liberalização)
```

### Abertura/Expansão de Mercado — Parte 2

_72 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(céu aberto | quinta liberdade | expansão de mercado | liberdades do ar)
```

### Acessibilidade — Parte 1

_158 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pessoa com deficiência | "PCD" | "PNAE" | necessidade especial | cão-guia | cão de assistência | suporte emocional | cadeira de rodas | embarque prioritário)
```

### Acessibilidade — Parte 2

_135 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acessibilidade | espectro autista | "TEA" | obesidade | finger | inclusão | gratuidade)+(aviação | aéreo | aeroporto | aeronave | voo)
```

### Acidentes Aéreos — Parte 1

_147 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acidente aéreo | acidente aeronáutico | "CENIPA" | queda de avião | queda de aeronave | colisão | incidente aéreo | caixa preta | gravador de voo)
```

### Acidentes Aéreos — Parte 2

_110 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("RBAC 153" | investigação de acidente | prevenção de acidente)+(aviação | aéreo | aeroporto | aeronave | voo)
```

### Acordo Aéreo

_158 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acordo de serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | reciprocidade)+(aviação | aéreo | aeroporto | aeronave | voo)
```

### Acordo Comercial

_117 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(acordo comercial | acordo bilateral | tratado | acordo internacional)+(aviação | aéreo | aeroporto | aeronave | voo)
```

### Acordo sobre Serviços Aéreos

_118 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviços aéreos | "ASA" | acordo bilateral | direitos de tráfego | liberdades do ar | transporte aéreo internacional)
```

### Administração Pública

_120 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(administração pública | servidor público | gestão pública | eficiência administrativa)+("ANAC" | aviação | aeronáutica)
```

### Aeroclubes

_78 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroclube | aerodesportivo | aviação desportiva | clube aeronáutico | "FNAC")
```

### Aeroporto — Parte 1

_156 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroporto | terminal aeroportuário | infraestrutura aeroportuária | aeroporto regional | "INFRAERO" | aeródromo | pista de pouso | terminal de passageiros)
```

### Aeroporto — Parte 2

_114 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(capacidade aeroportuária | ampliação de aeroporto | reforma de aeroporto | construção de aeroporto | homologação)
```

### Aeródromos

_103 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeródromo | pista de pouso | heliporto | heliponto | registro de aeródromo | homologação de aeródromo)
```

### Agências Reguladoras — Parte 1

_135 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(agência reguladora | autonomia regulatória | mandato | quarentena | sabatina | independência regulatória | "ANATEL" | "ANEEL" | "ANP")
```

### Agências Reguladoras — Parte 2

_77 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carreira de regulação | servidor de agência reguladora | cargo de regulação)
```

### Audiência Pública

_115 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(audiência pública | consulta pública | participação social | tomada de subsídios)+("ANAC" | aviação | aeronáutica)
```

### Autorização Eletrônica de Viagem (AEV)

_112 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("AEV" | autorização eletrônica de viagem | visto eletrônico | "ESTA" | viagem sem visto | menor desacompanhado)
```

### Aviação Elétrica (eVTOLs)

_112 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("eVTOL" | aeronave elétrica | carro voador | táxi aéreo | decolagem vertical | mobilidade aérea urbana | "UAM")
```

### Aviação Regional — Parte 1

_116 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação regional | voo regional | aeroporto regional | "RETAR" | subsídio | rota regional | conectividade regional)
```

### Aviação Regional — Parte 2

_129 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(interior do Brasil | fomento | programa de aviação regional | Amazônia | Região Norte | Região Nordeste)+(aviação | aéreo | voo)
```

### Aviação agrícola

_125 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação agrícola | aeronave agrícola | pulverização aérea | aplicação aérea | avião agrícola | "RBAC 137" | piloto agrícola)
```

### Aviação ilegal

_117 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aviação ilegal | aeronave clandestina | voo clandestino | táxi aéreo irregular | operação irregular | aeropirataria)
```

### Aéreas

_104 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(companhia aérea | empresa aérea | transporte aéreo | operadora aérea | fiscalização de companhia aérea)
```

### Bagagem — Parte 1

_129 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(bagagem | franquia de bagagem | bagagem de mão | despacho de bagagem | extravio de bagagem | excesso de bagagem | Resolução 400)
```

### Bagagem — Parte 2

_82 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(dano à bagagem | peso de bagagem | etiqueta de bagagem | rastreamento de bagagem)
```

### Balonismo

_86 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(balonismo | balão | aeróstato | voo de balão)+(aviação | aéreo | tripulado | esporte)
```

### CPI

_98 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("CPI" | comissão parlamentar de inquérito)+(aviação | aéreo | companhia aérea | transporte aéreo)
```

### CPMI-INSS

_57 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("INSS" | comissão mista | "CPMI" | fraude | previdência)
```

### Cabotagem

_73 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(cabotagem | transporte aéreo doméstico | voo doméstico | Amazônia Legal)
```

### Cancelamento de voo

_102 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(cancelamento de voo | voo cancelado | reembolso | compensação | assistência material | Resolução 400)
```

### Carreira da Regulação

_109 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carreira de regulação | "EPPGG" | analista de regulação | concurso | servidor)+("ANAC" | agência reguladora)
```

### Codeshare

_90 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(codeshare | código compartilhado | voo compartilhado | interline | acordo de interlinhas)
```

### Combate a Pedofilia

_126 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pedofilia | abuso sexual | tráfico de menores | exploração sexual | proteção de criança)+(aeronave | aéreo | aeroporto | voo)
```

### Concessões — Parte 1

_109 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(concessão de aeroporto | concessão aeroportuária | licitação | privatização | relicitação | outorga | "PPP")
```

### Concessões — Parte 2

_78 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(contrato de concessão | leilão de aeroporto | Viracopos | Galeão | Congonhas)
```

### Contratação de seguro viagem INTERNACIONAL

_68 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(seguro viagem | seguro viagem internacional | seguro de passageiro)
```

### Criação de Programa Especial para regularização de dívidas fiscais

_116 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PERT" | parcelamento | regularização fiscal | refinanciamento | débito fiscal)+(aviação | companhia aérea | aéreo)
```

### Criação de empresa pública

_87 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(empresa pública | empresa estatal | companhia estatal)+(aviação | aeronáutica | aéreo)
```

### Criação de subcomissão

_70 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(subcomissão | comissão especial)+(aviação | aéreo | transporte aéreo)
```

### Crise humanitária dos Yanomami

_93 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Yanomami | terra indígena | aeromédico | voo humanitário)+(aviação | aéreo | aeronave | voo)
```

### Desembarque de cargas especiais

_127 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(carga especial | carga perigosa | mercadoria perigosa | bateria de lítio | transporte de carga)+(aeronave | aéreo | aeroporto)
```

### Direitos do Consumidor

_134 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(direito do consumidor | "CDC" | "PROCON" | indenização | reclamação | Resolução 400)+(aviação | aéreo | companhia aérea | passageiro)
```

### Direitos do Passageiro

_122 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(direitos do passageiro | Resolução 400 | assistência material | atraso de voo | overbooking | reacomodação | indenização)
```

### Drones — Parte 1

_98 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(drone | "VANT" | "ARP" | "RPAS" | aeronave remotamente pilotada | aeromodelo | registro de drone)
```

### Drones — Parte 2

_79 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(operação de drone | e-conspicuidade | "UTM" | tráfego de drone | contra-drone)
```

### Efeito Estufa

_146 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(emissão de carbono | descarbonização | compensação de carbono | "CORSIA" | emissão de CO2 | pegada de carbono)+(aviação | aéreo | aeronave | voo)
```

### Embarque Armado

_123 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(embarque armado | policial armado | arma de fogo a bordo | sky marshal | porte de arma)+(aeronave | aéreo | voo | aviação)
```

### Embraer

_69 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Embraer | indústria aeronáutica | fabricante de aeronave | "E-jets")
```

### Embratur

_44 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Embratur)+(aviação | aéreo | turismo | voo)
```

### Empresas aéreas

_125 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(companhia aérea | empresa de aviação | transportadora aérea | "LATAM" | "GOL" | "Azul" | "VOEPASS" | falência | intervenção)
```

### Enchentes no RS

_120 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(enchentes | Rio Grande do Sul | desastre natural | calamidade pública | alagamento)+(aeroporto | aviação | aéreo | voo)
```

### FNAC

_62 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("FNAC" | Fundo Nacional da Aviação Civil | fundo aeronáutico)
```

### FUNGETUR

_59 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("FUNGETUR" | fundo de turismo)+(aviação | aéreo | turismo)
```

### Fadiga

_130 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fadiga | jornada de trabalho | hora de voo | descanso | "RBAC 117" | tempo de voo)+(tripulação | tripulante | aeronauta | piloto)
```

### Fingers

_79 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(finger | ponte de embarque | manga de embarque)+(aeroporto | aeronave | aéreo)
```

### Fiscalização

_136 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fiscalização | auditoria | inspeção | certificação | auto de infração | multa | poder de polícia)+("ANAC" | aviação | aéreo | aeronave)
```

### Gratuidade

_139 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(gratuidade | passagem gratuita | isenção de tarifa | passe livre | passagem grátis | tarifa zero)+(aéreo | aviação | voo | passagem aérea)
```

### Homenagens

_120 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(moção de aplauso | moção de louvor | homenagem | voto de aplauso | solenidade)+(aviação | aeronáutica | aéreo | "ANAC")
```

### INFRAERO

_65 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("INFRAERO" | Empresa Brasileira de Infraestrutura Aeroportuária)
```

### IPVA de aeronaves

_125 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("IPVA" | imposto sobre aeronave | tributação de aeronave | propriedade de aeronave)+(aeronave | helicóptero | avião | aéreo)
```

### Indicação de Diretor

_99 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(indicação de diretor | nomeação | sabatina | diretoria | presidente)+("ANAC" | agência reguladora)
```

### Infraestrutura

_149 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(infraestrutura aeroportuária | infraestrutura aeronáutica | investimento | obra | ampliação de terminal)+(aeroporto | aviação | aeronáutico | aéreo)
```

### Instalações Aeroportuárias

_152 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(instalação aeroportuária | terminal de passageiros | saguão | área restrita | pátio de aeronaves | torre de controle | sala VIP)+(aeroporto | aeronave)
```

### Instituição de Protocolo Nacional de Controle de Aeronaves de Alto Risco Estratégico (PNCAARE)

_126 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PNCAARE" | alto risco estratégico | aeronave suspeita | interceptação | risco à segurança nacional)+(aeronave | aéreo | voo)
```

### Isenção das taxas de pouso, taxa de permanência e taxa de pátio

_127 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(taxa de pouso | taxa de permanência | taxa de pátio | tarifa aeroportuária | isenção de tarifa)+(aeroporto | aeronave | aéreo)
```

### Isenções e incentivos fiscais - CIAS AÉREAS

_148 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(isenção fiscal | incentivo fiscal | desoneração | benefício fiscal | "PERSE" | ICMS | PIS | COFINS)+(companhia aérea | aviação | aéreo | querosene)
```

### LAI

_95 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Lei de Acesso à Informação | "LAI" | transparência | dados abertos)+("ANAC" | aviação | aéreo)
```

### Lei Ingride Guimarães

_97 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Ingride Guimarães | proteção da mulher | violência | assédio)+(aeronave | aéreo | voo | aviação)
```

### Low Cost

_114 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(low cost | baixo custo | tarifa básica | tarifa basic | ultra low cost)+(aérea | aviação | companhia aérea | voo)
```

### Manutenção de Aeroclubes

_78 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeroclube | manutenção de aeroclube | apoio a aeroclube | aviação desportiva)
```

### Marcação de assento — Parte 1

_126 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(marcação de assento | seleção de assento | cobrança de assento | assento preferencial | escolha de assento | assento família)
```

### Marcação de assento — Parte 2

_112 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(venda de assento | assento de emergência | criança ao lado | assento infantil)+(aeronave | avião | voo | aéreo)
```

### Operação Rastreio

_107 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(operação rastreio | rastreamento de aeronave | operação policial)+(aeroporto | aeronave | aéreo | tráfico)
```

### Organização de grandes eventos

_115 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(grandes eventos | Copa do Mundo | Olimpíadas | "COP30" | evento internacional)+(aviação | aeroporto | aéreo | voo)
```

### Orçamento

_124 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(orçamento | "LOA" | "PPA" | dotação orçamentária | contingenciamento | corte de orçamento)+("ANAC" | aviação civil | aéreo)
```

### PATEN

_78 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PATEN" | programa de atenção especial | passageiro com necessidade especial)
```

### PERSE

_98 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PERSE" | programa emergencial | setor de eventos | benefício fiscal)+(aviação | turismo | aéreo)
```

### PPA 2024/2027

_93 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PPA" | plano plurianual | plano plurianual 2024)+(aviação | transporte aéreo | aeronáutica)
```

### PROCON

_99 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("PROCON" | reclamação | defesa do consumidor | denúncia)+(companhia aérea | aviação | aéreo | voo)
```

### Paraquedismo

_74 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(paraquedismo | salto de paraquedas | paraquedas | escola de paraquedismo)
```

### Passageiro indisciplinado

_137 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(passageiro indisciplinado | passageiro perturbador | comportamento inadequado | passageiro agressivo | expulsão | proibição de embarque)
```

### Passagem Aérea — Parte 1

_104 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(passagem aérea | bilhete aéreo | tarifa aérea | remarcação | reembolso | no-show | multa de remarcação)
```

### Passagem Aérea — Parte 2

_86 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(câmbio de passagem | transferência de bilhete | alteração de voo | preço de passagem)
```

### Perda de bem

_102 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(perda de bagagem | extravio de carga | bem perdido | responsabilidade)+(aeronave | aeroporto | aéreo)
```

### Pessoas desaparecidas

_104 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(pessoa desaparecida | desaparecimento | banco de dados de desaparecidos)+(aeroporto | aeronave | aéreo)
```

### Plano de trabalho do MPOR

_71 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Ministério de Portos e Aeroportos | "MPOR" | plano de trabalho | meta)
```

### Pouso da aeronave estrangeira

_90 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronave estrangeira | aeronave sancionada | pouso irregular | sobrevoo | aeronave russa)
```

### Pouso e decolagem na Amazônia Legal

_114 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Amazônia Legal | Amazônia | Região Norte | pista no interior | conectividade)+(pouso | aviação | aeroporto | voo)
```

### Prestação de Serviço Público

_109 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviço público | serviço essencial | qualidade do serviço)+(transporte aéreo | aviação | aeroporto | aéreo)
```

### Processos Judiciais

_121 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(ação judicial | processo judicial | litígio | decisão judicial | tutela)+("ANAC" | aviação | companhia aérea | aeronave)
```

### Programa VOA BRASIL

_122 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Voa Brasil | passagem para baixa renda | tarifa social | democratização | "BPC")+(aéreo | aviação | passagem aérea | voo)
```

### Programa de Fidelidade/Milhagem

_115 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(programa de fidelidade | milhagem | milhas aéreas | pontos | Smiles | TudoAzul | Latam Pass | expiração de milhas)
```

### Proibição de celulares para funcionários

_125 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(celular de funcionário | proibição de celular | dispositivo eletrônico)+(aeroporto | torre de controle | aeronave | aviação)
```

### Proteção à Mulher

_136 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(proteção da mulher | assédio sexual | violência contra a mulher | feminicídio | assento para mulher)+(aeronave | aéreo | voo | aviação)
```

### Quantitativo de pessoal ANAC

_101 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(quadro de pessoal | concurso público | servidores | déficit de pessoal | força de trabalho)+("ANAC")
```

### Querosene de Aviação (QAV)

_110 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(querosene de aviação | "QAV" | combustível de aviação | abastecimento | into-plane | subsídio ao combustível)
```

### RBAC 153 e 154

_73 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("RBAC 153" | "RBAC 154" | regulamento de aeródromo | norma de aeroporto)
```

### Reforma Tributária

_107 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(reforma tributária | "IVA" | "CBS" | "IBS" | tributação)+(aviação | setor aéreo | aéreo | companhia aérea)
```

### Registro de Aeronave

_109 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(registro de aeronave | matrícula de aeronave | "RAB" | transferência de aeronave | certificado de matrícula)
```

### Regulamentação de profissão — Parte 1

_115 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronauta | piloto | licença | certificado de habilitação | "CHT" | mecânico aeronáutico | controlador de tráfego)
```

### Regulamentação de profissão — Parte 2

_94 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(instrutor de voo | habilitação | regulamentação de profissão)+(aviação | aeronáutico | aéreo)
```

### Regulamentação de profissão de Aeronauta; Cabotagem

_79 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(aeronauta | tripulante | regulamentação de aeronauta | profissão de aeronauta)
```

### Regulação

_115 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(regulação | norma | resolução | marco regulatório | política regulatória)+("ANAC" | aviação | aéreo | aeronáutico)
```

### Resolução 400

_83 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(Resolução 400 | Resolução ANAC 400 | direitos do passageiro | norma de passageiro)
```

### SAF - Combustíveis do Futuro

_134 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("SAF" | combustível sustentável | sustainable aviation fuel | biocombustível | "QAV" sustentável | ProBioQAV | combustível renovável)
```

### Segurança Operacional — Parte 1

_143 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança operacional | safety management | "SMS" | "RBAC 119" | cultura de segurança | prevenção de acidente)+(aviação | aéreo | aeronáutico)
```

### Segurança Operacional — Parte 2

_82 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(fadiga | meteorologia | análise de risco)+(segurança operacional | aviação | voo)
```

### Segurança de Voo

_98 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança de voo | segurança aeronáutica | risco de colisão | "TCAS" | "ILS" | alerta de tráfego)
```

### Segurança do Aeroporto

_133 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(segurança aeroportuária | controle de acesso | perímetro de segurança | vigilância | polícia federal)+(aeroporto | terminal | aéreo)
```

### Serviço de Turismo

_104 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(turismo | pacote turístico | charter | voo fretado | serviço turístico)+(aéreo | aviação | avião | voo)
```

### Serviços aéreos

_123 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(serviços aéreos | transporte aéreo regular | voo regular | "HOTRAN" | autorização de serviço aéreo | rota aérea | "CONAC")
```

### Sistema de Segurança e Controle do transporte aéreo

_122 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(controle de tráfego aéreo | "SISCEAB" | "DECEA" | controle do espaço aéreo | radar aeronáutico | gestão de tráfego aéreo)
```

### Slots

_133 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(slot | slot aeroportuário | distribuição de slot | coordenação horária | banco de horas)+(aeroporto | Congonhas | Guarulhos | aéreo)
```

### Sustentabilidade

_129 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(sustentabilidade | meio ambiente | pegada de carbono | aviação verde | emissão | ruído)+(aviação | aeroporto | aeronave | aéreo)
```

### Sustentabilidade/Tarifas/taxas

_106 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(taxa ambiental | contribuição climática | tarifa de sustentabilidade)+(aviação | aéreo | aeroporto | voo)
```

### TEA

_150 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("TEA" | transtorno do espectro autista | autista)+(aviação | aéreo | aeroporto | voo | passageiro | sala multissensorial | gratuidade | acompanhante)
```

### TFAC

_79 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("TFAC" | taxa de fiscalização | contribuição)+(aviação civil | "ANAC" | aéreo)
```

### Tarifa Aeroportuária

_122 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa aeroportuária | taxa aeroportuária | tarifa de pouso | tarifa de embarque | tarifa de uso | tarifa de armazenagem)
```

### Tarifa Emergencial

_107 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa emergencial | preço máximo | teto tarifário | controle de preço)+(aéreo | aviação | passagem | voo)
```

### Tarifas/Taxas

_151 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa aérea | taxa de aviação | tarifação | transparência tarifária | cobrança adicional | abuso tarifário)+(aéreo | aviação | voo | companhia aérea)
```

### Transporte de pets — Parte 1

_120 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(transporte de animal | pet no avião | animal de estimação | porão | cabine | cão-guia)+(aeronave | aéreo | voo | avião)
```

### Transporte de pets — Parte 2

_92 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(suporte emocional | bem-estar animal | "PNAE")+(aeronave | aéreo | voo | transporte animal)
```

### Tripulação estrangeira (emergência ou calamidade pública)

_118 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tripulação estrangeira | piloto estrangeiro | tripulante estrangeiro | calamidade)+(aviação | aéreo | voo | aeronave)
```

### Tromboembolismo

_89 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tromboembolismo | trombose venosa | "TVP" | trombose)+(voo | aéreo | passageiro | avião)
```

### Turismo

_118 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(turismo | fomento ao turismo | destino turístico | conectividade | turismo doméstico)+(aéreo | aviação | avião | voo)
```

### Táxi aéreo

_73 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(táxi aéreo | aerotáxi | operador de táxi aéreo | táxi aéreo clandestino)
```

### VOEPASS

_70 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+("VOEPASS" | Voe Pass | "ATR72" | Vinhedo | queda de avião | acidente)
```

### Viagem de autoridade

_117 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(viagem oficial | aeronave oficial | passagem de autoridade | milhas de servidor)+(aéreo | aviação | avião | governo)
```

### Visita Técnica

_129 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(visita técnica | diligência externa | visita parlamentar | inspeção parlamentar)+(aviação | aeroporto | companhia aérea | aéreo)
```

### Voo Livre

_64 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(voo livre | asa delta | parapente | paraglider | esporte aéreo)
```

### Cobrança de tarifas de armazenagem, remoção e capatazia sobre cargas

_140 caracteres no corpo_

```
(ANAC | Agencia Nacional de Aviacao Civil | Agência Nacional de Aviação Civil)+(tarifa de armazenagem | capatazia | remoção de carga | taxa de armazenagem | terminal de carga)+(aeroporto | aéreo | importação | aeronave)
```
