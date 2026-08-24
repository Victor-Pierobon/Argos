# IPVA de aeronaves

## Resumo

- **Candidatos brutos**: 228 (Câmara: 198 antes / 13 depois de `--exigir-aviacao`; Senado+Congresso: 30 antes / 8 depois)
- **Piloto final**: 21 linhas
- **Aprovados**: 16 (76%)
- **Reprovados**: 5
- **Filtro usado**: `--exigir-aviacao`
- **Volume pequeno** (dezenas) — curadoria direta, linha a linha, com leitura do texto integral em `cache/textos/` para cada uma das 21 propostas (a ementa isolada não bastava para julgar a maioria — ver item 1).

## Observações e decisões não óbvias

1. **A ementa não bastava para curar este tema.** A maioria das propostas com keyword `"ipva"` tem ementa genérica ("Estabelece normas gerais... IPVA...") sem citar aeronave — só o corpo do projeto de lei revela se ele estende a base de incidência do IPVA a veículos aéreos/aquáticos (debate real desde a PEC 45/2019: hoje o IPVA só atinge veículos terrestres). Fui ao texto integral (`cache/textos/CD_<id>.txt` / `SF_<id>.txt`, id obtido cruzando `identificacao`/`numero`+`ano`+`siglaTipo` nos JSONs de `cache/camara/` e `cache/senado/`) de cada uma das 21 linhas antes de decidir.
2. **`voo`, `embarque`, `tripulação`, `piloto` em `TERMOS_AVIACAO` são termos genéricos que colidem fora de aviação** (`config/settings.py`): `"embarque"` bateu em contexto de ônibus/BRT (`CD|PL 1625/2019`, `SF|PLS 423/2015`), o que por si só não prova relação com o tema — sempre confirmei contra o corpo do texto.
3. **Colisão "propriedade de aeronave" ≠ "imposto sobre a propriedade de aeronave"**: `SF|PLS 258/2016` (Código Brasileiro de Aeronáutica, recodificação completa) usa a frase no sentido de registro/domínio civil da aeronave (matrícula, transferência de propriedade), não como tributo — reprovado apesar do match literal da keyword, pois o PL não cria nem altera nenhum imposto.
4. **Requerimento aprovado por conteúdo, não pela ementa**: `SF|REQ 15/2023 - CCJ` pede audiência pública sobre a PEC 45/2019 (reforma tributária); a ementa não menciona aeronave, mas a justificativa do requerimento discute explicitamente a crítica a "a proposta inclui aeronaves e embarcações no IPVA" — aprovado por ser um posicionamento real sobre o objeto do tema, embutido em requerimento sobre tema mais amplo (mesmo critério de HANDOFF §3-B item 4, "dispositivo real...mesmo embutido em lei/matéria mais ampla").
5. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 21 linhas, muito abaixo do teto de 1000).

## Aprovados (16)

| Chave Proposição | Ementa |
|---|---|
| CD|PLP 219/2016 | Estabelece normas gerais acerca do Imposto sobre a Propriedade de Veículos Automotores (IPVA); Art. 2º inclui explicitamente "propriedade de veículos aéreos" na incidência. |
| CD|PLP 226/2016 | Institui o Imposto sobre a Propriedade de Aeronaves e Embarcações (IPAE). |
| CD|PLP 398/2017 | Normas gerais de IPVA que definem expressamente aeronave como espécie de veículo automotor tributável (por peso máximo de decolagem). |
| CD|PLP 100/2019 | Normas gerais de IPVA que tratam da não incidência sobre veículos aéreos/marítimos — debate direto sobre trazer aeronaves para a base do imposto. |
| CD|PLP 156/2019 | Institui o Imposto sobre a Propriedade de Aeronaves e Embarcações (IPAE). |
| CD|PLP 11/2021 | Institui o Imposto sobre a Propriedade de Aeronaves e Embarcações (IPAE). |
| CD|PLP 42/2022 | Reduz o IPVA e discute expressamente jurisprudência do STF sobre embarcações/aeronaves fora do campo de incidência do IPVA. |
| CD|PLP 12/2023 | Normas tributárias gerais do IPVA que incluem "veículos aéreos com capacidade para transportar no mínimo uma pessoa" na base tributável. |
| CD|PLP 180/2023 | IPVA de uso rural — exclui expressamente veículos automotores terrestres, aéreos e aquáticos de uso rural comprovado. |
| CD|PLP 17/2024 | IPVA de uso rural — trata da não incidência sobre veículos terrestres, aéreos e aquáticos de uso rural. |
| CD|PLP 89/2025 | Normas gerais de cobrança do IPVA; fato gerador é veículo terrestre, aquático ou aéreo, com exceções para aeronaves agrícolas. |
| SF|PEC 110/2019 | Reforma tributária: "o IPVA passa a atingir aeronaves e embarcações", excluindo veículos comerciais de pesca/transporte público. |
| SF|PEC 35/2023 | Reforma tributária: amplia expressamente o IPVA a veículos aquáticos e aéreos de luxo ("lanchas e jatinhos"). |
| SF|PEC 72/2023 | Discute a incongruência histórica de tributar automóveis mas não barcos/aeronaves via IPVA. |
| SF|REQ 15/2023 - CCJ | Requerimento de audiência sobre a PEC 45/2019 cuja justificativa critica a inclusão de aeronaves e embarcações na base do IPVA. |
| SF|PLP 138/2025 | Normas gerais de IPVA com isenções específicas para aeronaves agrícolas e de operador certificado (serviços aéreos a terceiros). |

## Reprovados (5)

| Chave Proposição | Motivo da exclusão |
|---|---|
| CD|PL 396/2015 | Regula a profissão de despachante público; "registro de aeronaves no Departamento de Aviação Civil" aparece apenas num rol de registros que o profissional pode fazer — sem relação com tributação. |
| CD|PL 1625/2019 | Sobre Vale-Transporte urbano; "IPVA" aparece só numa tabela de custo de subsídio de tarifa de ônibus, e "embarque" bate em contexto de embarque em ônibus (BRT) — colisão dupla de keyword genérica. |
| SF|PLS 423/2015 | Altera o Código de Trânsito Brasileiro (apreensão/remoção de veículo terrestre); "IPVA" é citado de passagem ligado a licenciamento veicular, "embarque/desembarque" é de passageiros de ônibus — nada sobre aeronave. |
| SF|PLS 258/2016 | Código Brasileiro de Aeronáutica (recodificação ampla); "propriedade de aeronave" no sentido de registro/domínio civil, não de tributo — não cria nem altera imposto sobre aeronave. |
| SF|REQ 24/2022 - CE | Requerimento sobre beneficiamento indevido de verbas do FNDE; "IPVA" e "aeronave" aparecem incidentalmente num anexo jornalístico (custo de carro e voo em aeronave da FAB de um dos investigados) — sem relação com o tema. |
