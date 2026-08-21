# Codeshare

## Resumo

- **Candidatos brutos**: 47 (Câmara 43 + Senado/Congresso 4, após `--exigir-aviacao`)
- **Aprovados**: 42 (89%)
- **Reprovados**: 5
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: 1 linha em `Monitoramento_Consolidado.xlsx` para este tema -- `CD|PL 3169/2024` (tipo PL, em escopo; reencontrada no piloto, aprovada).

## Observações e decisões não óbvias

1. **33 dos 42 aprovados (70%) são Acordos sobre Serviços Aéreos bilaterais** (`MSC`, mensagens presidenciais submetendo tratados ao Congresso), batendo na keyword `"código compartilhado"`. Antes de aprovar em massa, verifiquei o texto integral de 5 amostras espalhadas entre 2016-2026 (MSC 458/2016, 557/2019, 758/2018, 173/2022, 609/2026) -- todas têm um artigo dedicado e explícito "Código Compartilhado" que estabelece o regime legal de codeshare entre as companhias aéreas designadas dos dois países (ex.: MSC 609/2026, Artigo 17: "qualquer empresa aérea designada de uma Parte poderá celebrar acordos comerciais de código compartilhado com uma empresa ou empresas aéreas de qualquer das Partes..."). Não é menção incidental -- é o dispositivo operativo real que regula juridicamente o codeshare entre as companhias dos países signatários, mesmo embutido em um acordo aéreo mais amplo (critério HANDOFF §3-B item 4). Aprovadas todas as 33.
2. **Sobreposição esperada com o tema "Acordo Aéreo" (já concluído)**: os mesmos MSCs de acordos de serviços aéreos provavelmente já constam na Definitiva sob o tema "Acordo Aéreo". Isso é o comportamento pretendido do pipeline -- dedup é por chave composta `(Chave Proposição, Tema)`, permitindo a mesma proposição aparecer uma vez por tema relevante (HANDOFF §3-B item 7) -- e de fato o merge não encontrou nenhuma duplicata pré-existente sob `(Chave Proposição, "Codeshare")`, confirmando que a inserção foi limpa.
3. **`CD|PDC 565/2016`** (aprovado): susta "os efeitos dos §§ 2º e 3º do art. 7º" da Resolução ANAC nº 400/2016 -- confirmado no texto integral do próprio PDC (Art. 1º lista os dispositivos sustados). O § 2º do art. 7º é exatamente a regra de rateio de custo de correção de nome em "voo internacional que envolva operadores diferentes (interline)". Dispositivo operativo real e específico sobre interline, mesmo a resolução tratando de Condições Gerais de Transporte Aéreo em geral.
4. **Mesma cláusula "interline" reaparece em 3 outros projetos** (`CD|PL 3759/2020`, `SF|PLS 444/2018`, `SF|PL 1444/2024`) -- todos alteram o Código Brasileiro de Aeronáutica reproduzindo o texto do § 2º do art. 7º/art. 36/art. 48 da Resolução 400 ("No caso de voo internacional que envolva operadores diferentes (interline), os custos da correção podem ser repassados ao passageiro"), com uma exceção específica para voos interline/codeshare. `SF|PLS 444/2018` e `SF|PL 1444/2024` parecem ser a mesma proposta reapresentada em legislaturas diferentes (ementa idêntica: impedir cobrança de multas por erro de nome). Todos aprovados por conterem regra operativa específica e diferenciada para voos codeshare/interline.
5. **`SF|PL 4567/2023`** (aprovado): "Dispõe sobre a regulação da aviação comercial" -- projeto amplo que inclui, no Art. IX das definições, uma definição formal de "código compartilhado" ("acordo de cooperação comercial por meio do qual uma empresa aérea permite que outra empresa aérea utilize seu código designador em um voo da primeira..."). Objeto direto do tema.
6. **`CD|RIC 769/2021`** e **`CD|RIC 3473/2024`** (aprovados): ambos pedem informações especificamente sobre acordos de codeshare entre companhias aéreas (LATAM/AZUL e LATAM/VOEPASS respectivamente) -- confirmado que as perguntas numeradas do requerimento incluem pergunta direta sobre codeshare/joint venture, não apenas menção de contexto.
7. **`CD|RIC 3039/2025`** (reprovado, caso mais próximo de aprovação): também trata da relação LATAM/VOEPASS, mas ao ler o texto integral completo, os 10 itens de informação requeridos (a-j) tratam inteiramente da readequação da malha aérea regional após a suspensão da VOEPASS -- nenhum deles pergunta sobre o acordo de codeshare em si, que aparece só uma vez, na justificativa, como contexto histórico ("caráter histórico da atuação da VOEPASS como operadora regional subsidiária em codeshare com a Latam"). Diferente do RIC 769/2021 e RIC 3473/2024, que têm pergunta explícita sobre codeshare no corpo do requerimento. Mais alinhado ao tema "Aviação Regional" do que "Codeshare".
8. **`CD|PL 5031/2024` e `CD|PL 5033/2024`** (reprovados, ementas idênticas -- comitê de apoio a vítimas de acidentes aéreos): citam "acordo de código compartilhado" apenas para estender a obrigação de formalizar acordo extrajudicial de liberação de restos mortais às empresas parceiras de codeshare da transportadora original (Art. VIII). Uso instrumental do termo para definir escopo de responsabilidade em matéria totalmente diferente, sem qualquer disposição regulando o codeshare em si.
9. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 47 linhas, bem abaixo do teto de 1000).

## Aprovados (42)

| Chave Proposição | Motivo da aprovação |
|---|---|
| CD|PDC 565/2016 | Susta §§ 2º/3º do art. 7º da Resolução ANAC 400/2016 -- exatamente a regra de rateio de custo em voo interline. |
| CD|MSC 205/2016 | Acordo sobre Serviços Aéreos Brasil-Peru; contém artigo dedicado "Código Compartilhado". |
| CD|MSC 206/2016 | Acordo sobre Serviços Aéreos Brasil-Índia; artigo dedicado "Código Compartilhado". |
| CD|MSC 207/2016 | Acordo de Serviços Aéreos Brasil-Cuba; artigo dedicado "Código Compartilhado". |
| CD|MSC 209/2016 | Acordo sobre Serviços Aéreos Brasil-Ucrânia; artigo dedicado "Código Compartilhado". |
| CD|MSC 458/2016 | Acordo Multilateral de Céus Abertos CLAC; cláusula explícita de "acordos de código compartilhado". |
| CD|MSC 578/2016 | Acordo sobre Serviços Aéreos Brasil-Jamaica; artigo dedicado "Código Compartilhado". |
| CD|MSC 579/2016 | Acordo sobre Serviços Aéreos Brasil-Nova Zelândia; artigo dedicado "Código Compartilhado". |
| CD|MSC 580/2016 | Acordo sobre Serviços Aéreos Brasil-Equador; artigo dedicado "Código Compartilhado". |
| CD|MSC 573/2016 | Acordo sobre Serviços Aéreos Brasil-Costa Rica; artigo dedicado "Código Compartilhado". |
| CD|MSC 78/2017 | Acordo sobre Serviços Aéreos Brasil-Paraguai; artigo dedicado "Código Compartilhado". |
| CD|MSC 314/2017 | Acordo sobre Serviços Aéreos Brasil-Cabo Verde; artigo dedicado "Código Compartilhado". |
| CD|MSC 463/2017 | Acordo sobre Serviços Aéreos Brasil-Seychelles; artigo dedicado "Código Compartilhado". |
| CD|MSC 477/2018 | Acordo sobre Serviços de Transporte Aéreo Brasil-Guatemala; artigo dedicado "Código Compartilhado". |
| CD|MSC 580/2018 | Acordo sobre Serviços Aéreos Brasil-Côte d'Ivoire; artigo dedicado "Código Compartilhado". |
| CD|MSC 582/2018 | Acordo sobre Serviços Aéreos Brasil-República Dominicana; artigo dedicado "Código Compartilhado". |
| CD|MSC 583/2018 | Acordo sobre Serviços Aéreos Brasil-Benim; artigo dedicado "Código Compartilhado". |
| CD|MSC 586/2018 | Acordo sobre Serviços Aéreos Brasil-Vietnã; artigo dedicado "Código Compartilhado". |
| CD|MSC 587/2018 | Acordo sobre Serviços Aéreos Brasil-Guyana; artigo dedicado "Código Compartilhado". |
| CD|MSC 652/2018 | Acordo sobre Serviços Aéreos Brasil-Sri Lanka; artigo dedicado "Código Compartilhado". |
| CD|MSC 653/2018 | Acordo sobre Serviços Aéreos Brasil-Turquia; artigo dedicado "Código Compartilhado". |
| CD|MSC 758/2018 | Acordo Brasil-Canadá sobre Transporte Aéreo; cláusula explícita "2. Código Compartilhado". |
| CD|MSC 557/2019 | Acordo sobre Serviços Aéreos Brasil-Israel; artigo dedicado "Código Compartilhado" (Art. 17). |
| CD|MSC 36/2020 | Acordo sobre Serviços Aéreos Brasil-Países Baixos; contém dispositivo de código compartilhado. |
| CD|MSC 77/2020 | Acordo sobre Serviços Aéreos Brasil-Países Baixos (Sint Maarten); mesma matéria/estrutura do MSC 36/2020. |
| CD|MSC 173/2022 | Acordo sobre Serviços Aéreos Brasil-Ruanda; artigo dedicado "Código Compartilhado" (Art. 16). |
| CD|MSC 174/2022 | Acordo sobre Serviços Aéreos Brasil-Angola; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 443/2023 | Acordo sobre Serviços Aéreos Brasil-Grécia; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|PL 3759/2020 | Art. 5º § 2º cria regra específica e diferenciada para "voos codeshare ou interline". |
| CD|RIC 769/2021 | Pergunta explícita: "Como o CADE avalia as operações de codeshare? Como diferenciá-las de um processo tradicional de fusão de empresas?" |
| CD|PL 3169/2024 | Objeto central do PL: obrigar aviso por escrito ao consumidor quando a venda de passagem envolver codeshare. |
| CD|PL 4656/2024 | Objeto central do PL: disciplinar a divulgação das operações de transporte de passageiros com código compartilhado. |
| CD|RIC 3473/2024 | Pergunta explícita: "Há algum acordo de codeshare ou joint venture?" entre LATAM e VOEPASS. |
| CD|MSC 62/2024 | Acordo sobre Transporte Aéreo Brasil-El Salvador; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 480/2024 | Acordo sobre Serviços Aéreos Brasil-Sérvia; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 93/2025 | Acordo sobre Serviços Aéreos Brasil-República Tcheca; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 867/2025 | Acordo sobre Serviços Aéreos Brasil-Antígua e Barbuda; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 866/2025 | Acordo sobre Serviços Aéreos Brasil-Reino Unido; mesma estrutura padrão de artigo dedicado a código compartilhado. |
| CD|MSC 609/2026 | Acordo sobre Serviços Aéreos Brasil-Eslovênia; artigo dedicado "Código Compartilhado" (Art. 17). |
| SF|PLS 444/2018 | Mesma cláusula "interline" (Art. 48 §2º) do PDC 565/2016 e PL 3759/2020, alterando o CBA. |
| SF|PL 4567/2023 | Art. IX define formalmente "código compartilhado" na regulação da aviação comercial. |
| SF|PL 1444/2024 | Mesma cláusula "interline" (Art. 48 §2º), provável reapresentação do PLS 444/2018. |

## Falsos-positivos (5)

| Chave Proposição | Motivo da exclusão |
|---|---|
| CD|PL 3359/2023 | Menciona "acordos de codeshare" apenas na justificativa (exemplo de prática de mercado de empresas aéreas estrangeiras); o dispositivo do PL altera o Código de Defesa do Consumidor de forma geral, sem qualquer disposição sobre codeshare. |
| CD|PL 5031/2024 | Cita "acordo de código compartilhado" apenas para estender o rol de empresas obrigadas a formalizar acordo extrajudicial de liberação de restos mortais de vítimas de acidentes aéreos (Art. VIII); o objeto real do PL é o comitê de apoio a vítimas de acidentes aéreos, sem disposição regulando codeshare em si. |
| CD|PL 5033/2024 | Duplicata de conteúdo do PL 5031/2024 (mesma ementa) -- mesmo uso instrumental do termo "código compartilhado", sem disposição regulando codeshare em si. |
| CD|RIC 3039/2025 | Menciona o "caráter histórico da atuação da VOEPASS como operadora regional subsidiária em codeshare com a Latam" apenas como contexto na justificativa; os 10 itens de informação requeridos tratam inteiramente da readequação da malha aérea regional, sem qualquer pergunta sobre o acordo de codeshare em si. |
| CN|VET 30/2016 | Cita "voos compartilhados" apenas nas razões do veto, como exemplo de operação que sofreria impacto de custo; o mérito do dispositivo vetado é adicional de tarifa aeroportuária e limite de investimento estrangeiro na aviação civil, sem disposição regulando codeshare em si. |
