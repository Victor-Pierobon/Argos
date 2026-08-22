# Efeito Estufa

## Resumo

- **Candidatos brutos**: 449 (Câmara 296 + Senado/Congresso 153, antes do filtro)
- **Após `--exigir-aviacao`**: 89 (Câmara 46 + Senado/Congresso 43)
- **Aprovados**: 26 (29%)
- **Reprovados**: 63
- **Filtro usado**: `--exigir-aviacao`

## Observações e decisões não óbvias

1. **Keywords do tema são todas genéricas de mudança climática** (`emissão/emissões de carbono`, `descarbonização`, `CORSIA`, `pegada de carbono` etc.), nenhuma delas menciona aviação -- por isso o filtro `--exigir-aviacao` é essencial, mas ele só garante que o texto *em algum ponto* cite um termo de aviação, não que exista relação real entre o dispositivo de efeito estufa e o de aviação. Boa parte do trabalho de curadoria foi verificar, no texto integral (`cache/textos/`), se as duas menções estão no mesmo dispositivo ou são coincidência de um documento longo (MPV orçamentária, plano regional plurianual, reforma tributária ampla).
2. **Núcleo real do tema = combustível sustentável de aviação (SAF/bioquerosene) e CORSIA.** A maioria dos aprovados gira em torno da linhagem legislativa do "Combustível do Futuro" (`PL 528/2020` → `PL 4516/2023` → lei sancionada com veto `VET 33/2024`) e do RenovaBio (`PL 9086/2017`, que já citava CORSIA e bioquerosene em 2017) -- ambos com o Programa Nacional de Combustível Sustentável de Aviação (ProBioQAV) como dispositivo operativo central. `PL 4196/2023` é uma proposição paralela com o mesmo ProBioQAV e menção explícita a CORSIA.
3. **Grupo de reprovação A -- colisão de homônimo (14 linhas)**: a lista de termos de aviação do pipeline inclui palavras genéricas (`piloto`, `embarque`, `aérea`, `aeronave`) que colidem com sentidos não aeronáuticos, confirmado no texto integral: `piloto` de "projeto-piloto/usina-piloto/planta-piloto/fase-piloto" (`CD|PL 5272/2019`, `CD|PL 528/2021`, `CD|PL 1001/2025`, `CD|PL 2401/2025`, `CD|PL 5808/2025`, `CD|PL 7092/2025`, `CD|PL 7093/2025`, `CD|PL 3744/2026`, `CD|PL 4358/2026`); `embarque` de passageiro de navio ou de operação de crédito à exportação (`CD|PL 733/2025`, `CD|PL 6139/2023`, `CN|VET 15/2026`); `pilotos`/`aeronaves`/`aérea` em contexto de embarcações pequenas ou pesquisa mineral aérea (`CD|PL 1472/2021`, `CD|PL 1295/2022`).
4. **Grupo de reprovação B -- menção administrativa incidental (13 linhas)**: "Ministério de Portos e Aeroportos", "aviação civil" ou "ANAC" aparecem só como item de uma lista genérica (estrutura ministerial, membro de conselho consultivo, ministério coordenador, tipo de infraestrutura, classificação tributária), totalmente desconectados do dispositivo de emissão de carbono do mesmo texto: `CD|MPV 1154/2023`, `CD|PLV 12/2023`, `CN|VET 17/2023` (mesma lei -- estrutura de Ministérios); `CD|PL 5816/2023`, `SF|PL 5816/2023` (hidrogênio de baixo carbono -- conselho consultivo); `CD|PL 6300/2025`; `CD|PL 6803/2025`; `CD|PLP 53/2024`; `CD|PLP 68/2024`, `CN|VET 7/2025`, `CN|VET 8/2026` (mesma lei -- reforma do IBS/CBS, que tem regras tributárias próprias para aviação e, em outro artigo não relacionado, para veículos/hidrogênio de baixo carbono); `CD|RIC 1816/2026`; `CD|MPV 1362/2026`.
5. **Grupo de reprovação C -- créditos extraordinários/mensagens orçamentárias (7 linhas)**: `emissão de carbono` bate no programa agrícola "Baixa Emissão de Carbono - ABC" e o termo de aviação bate em item orçamentário totalmente distinto (Secretaria de Aviação Civil, INFRAERO, Fundo Aeronáutico) na mesma tabela de milhares de linhas: `CD|MPV 667/2015`, `CD|MPV 839/2018`, `CD|MSC 596/2025`, `CD|MSC 1350/2025`, `CD|RIC 3664/2018`, `CN|VET 1/2024`, `CN|VET 4/2024`.
6. **Grupo de reprovação D -- licença para missão oficial/viagem internacional (10 linhas)**: `voo`/`aeroporto`/`passagem aérea` é só logística de deslocamento do parlamentar (inclusive para eventos sobre clima, como a COP28), sem qualquer dispositivo sobre efeito estufa no requerimento em si: `SF|REQ 230/2023`, `SF|REQ 324/2023`, `SF|REQ 330/2023`, `SF|REQ 361/2023`, `SF|REQ 669/2023`, `SF|REQ 586/2024`, `SF|REQ 139/2025`, `SF|REQ 140/2025`, `SF|REQ 237/2025`, `SF|REQ 513/2025`.
7. **Grupo de reprovação E -- fora de escopo, transporte marítimo (4 linhas)**: `SF|REQ 87/2024`, `SF|REQ 12/2025`, `SF|REQ 41/2025`, `SF|REQ 45/2025` tratam de descarbonização do transporte **marítimo** (IMO/MEPC) -- o termo de aviação batido foi `embarque`/`tripulação` em sentido genérico (aplicável a navios), sem relação com ANAC.
8. **Grupo de reprovação F -- energia offshore (3 linhas)**: `CD|PL 576/2021`, `SF|PL 576/2021`, `CN|VET 3/2025` (mesma lei) citam "rotas... ou aérea"/"segurança... aeronáutica" apenas como uma hipótese de exclusão territorial para instalação de estruturas offshore -- sem relação com o dispositivo de redução de emissões do mesmo texto, que trata da produção de energia.
9. **`CD|RIC 196/2024`** (aprovado): requerimento de informação sobre bicicletas elétricas e eVTOLs ("carros voadores") pedindo dados sobre redução de emissão de carbono no tráfego aéreo urbano -- inteiramente sobre o tema, mesmo sem citar keywords de aviação na ementa.
10. **`CD|PL 3234/2025`** (aprovado): institui contribuição tributária sobre transporte aéreo de luxo (jatos privados, classe executiva) com desconto de 50% para operadores que usem SAF, fiscalização pela ANAC -- dispositivo real e específico de efeito estufa na aviação.
11. **`CD|PL 1296/2026` e `CD|PL 4704/2026`** (idênticos, aprovados): programa de combustíveis renováveis da Amazônia Legal que define "combustíveis sustentáveis de aviação, inclusive SAF" como uma das categorias estratégicas reguladas -- dispositivo real, mesmo embutido em lei mais ampla (mesmo padrão do RenovaBio).
12. **`CN|VET 8/2025`** (aprovado): veto ao Paten (Programa de Aceleração da Transição Energética) -- lista "combustível sustentável de aviação (SAF)" entre as tecnologias prioritárias para redução de gases de efeito estufa.
13. **Grupo `SF|REQ 18/2024` a `SF|REQ 88/2024` (15 linhas, aprovadas)**: cadeia de requerimentos processuais do Senado (agendamento de audiência pública e inclusão de convidados) para instruir o `PL 528/2020` ("Combustíveis do Futuro", já aprovado acima por conter o ProBioQAV/SAF) -- inclui `SF|REQ 21/2024`, que pede a inclusão da ABEAR (associação das empresas aéreas) como convidada. Tratados como "requerimento inteiramente sobre o tema" mesmo quando o foco pontual do convite é biogás/biodiesel, por serem etapas processuais do mesmo projeto de lei aprovado. Decisão não óbvia, registrada aqui: prioriza recall (HANDOFF §7) diante da ambiguidade sobre se um convite de testemunha isolado conta como "dispositivo real".
14. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 89 linhas, bem abaixo do teto de 1000).

## Aprovados (26)

CD|PL 9086/2017, CD|PL 528/2020, CD|PL 3314/2021, CD|PL 4196/2023, CD|PL 4516/2023, CD|RIC 196/2024, CD|PL 3234/2025, CD|PL 1296/2026, CD|PL 4704/2026, CN|VET 33/2024, CN|VET 8/2025, SF|REQ 18/2024, SF|REQ 19/2024, SF|REQ 21/2024, SF|REQ 22/2024, SF|REQ 24/2024, SF|REQ 26/2024, SF|REQ 28/2024, SF|REQ 30/2024, SF|REQ 31/2024, SF|REQ 32/2024, SF|REQ 34/2024, SF|REQ 36/2024, SF|REQ 39/2024, SF|REQ 40/2024, SF|REQ 88/2024

Todas as aprovações têm dispositivo operativo real conectando efeito estufa/descarbonização à aviação (ProBioQAV/SAF, CORSIA, tributação de transporte aéreo por emissão, requerimento/audiência inteiramente sobre bill relevante) -- ver padrões descritos acima para os casos não óbvios.

## Reprovados (63)

**Grupo A -- colisão de homônimo (14)**:

CD|PL 5272/2019, CD|PL 528/2021, CD|PL 1001/2025, CD|PL 2401/2025, CD|PL 5808/2025, CD|PL 7092/2025, CD|PL 7093/2025, CD|PL 3744/2026, CD|PL 4358/2026, CD|PL 733/2025, CD|PL 6139/2023, CN|VET 15/2026, CD|PL 1472/2021, CD|PL 1295/2022

**Grupo B -- menção administrativa incidental (13)**:

CD|MPV 1154/2023, CD|PLV 12/2023, CN|VET 17/2023, CD|PL 5816/2023, SF|PL 5816/2023, CD|PL 6300/2025, CD|PL 6803/2025, CD|PLP 53/2024, CD|PLP 68/2024, CN|VET 7/2025, CN|VET 8/2026, CD|RIC 1816/2026, CD|MPV 1362/2026

**Grupo C -- créditos extraordinários/mensagens orçamentárias (7)**:

CD|MPV 667/2015, CD|MPV 839/2018, CD|MSC 596/2025, CD|MSC 1350/2025, CD|RIC 3664/2018, CN|VET 1/2024, CN|VET 4/2024

**Grupo D -- licença para missão oficial/viagem internacional (10)**:

SF|REQ 230/2023, SF|REQ 324/2023, SF|REQ 330/2023, SF|REQ 361/2023, SF|REQ 669/2023, SF|REQ 586/2024, SF|REQ 139/2025, SF|REQ 140/2025, SF|REQ 237/2025, SF|REQ 513/2025

**Grupo E -- fora de escopo, transporte marítimo (4)**:

SF|REQ 87/2024, SF|REQ 12/2025, SF|REQ 41/2025, SF|REQ 45/2025

**Grupo F -- energia offshore, menção incidental (3)**:

CD|PL 576/2021, SF|PL 576/2021, CN|VET 3/2025

**Casos individuais (12)**, motivo específico sem padrão comum (ver coluna "Motivo da sinalização" no piloto para o texto completo de cada um):

CD|PLP 559/2018, CD|PL 1582/2019, CD|PEC 45/2019, CD|PLV 30/2019, CD|RIC 1201/2020, CD|PL 5786/2023, CD|PL 5787/2023, CD|PL 64/2026, CD|PL 2275/2026, CN|VET 47/2024, CN|VET 51/2025, SF|REQ 457/2023
