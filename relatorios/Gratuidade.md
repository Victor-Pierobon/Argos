# Gratuidade

## Resumo

- **Candidatos brutos**: 2049 (Câmara: 1612→585 após `--exigir-aviacao`; Senado+Congresso: 437→276)
- **Piloto gerado**: 861 linhas
- **Aprovados**: 68 (7,9%)
- **Reprovados**: 793
- **Filtro usado**: `--exigir-aviacao`
- **Base manual de referência**: 24 linhas em `Monitoramento_Consolidado.xlsx`. Das 24, **14 foram reencontradas** no piloto e aprovadas; **10 ficaram fora** por gap estrutural de tipo (`MPOR`×6, `INC`×2 — tipos não consultados por `main.py`, gap já documentado em HANDOFF §5) e uma exceção pontual, `CD|PL 3641/2012`, ano fora do período coberto pelo cache atual (não investigado a fundo por custo — registrado aqui como gap).

## Observações e decisões não óbvias

1. **`passagem aérea`/`passagens aéreas` como keyword-âncora é extremamente genérica**: sozinha, ela bateu em 582 das 861 linhas (68%) — a maioria delas sobre milhagem, remarcação, reembolso, bagagem, regulação tarifária geral ou pedidos de informação administrativos, nada relacionado a gratuidade. Antes de reprovar o bloco inteiro por amostragem (conforme instrução de poupar tokens em blocos homogêneos), rodei uma segunda checagem por termos de benefício (`desconto|isenção|gratuit|franquia|reduz`) sobre essas 582 linhas: 15 continham termo de benefício e foram lidas individualmente (6 aprovadas — ver item 2); as demais ~570 foram amostradas duas vezes (30+25 linhas, seeds diferentes) sem nenhum falso-negativo encontrado, e reprovadas em bloco.
2. **Recall só via keyword genérica, sem "gratuidade" explícita**: `CD|PL 8275/2017` (franquia de bagagem gratuita a idosos/PCD), `CD|PL 2734/2019` e `CD|PL 4541/2016` (web check-in gratuito — mesmo padrão, ambas aprovadas), `CD|PL 5639/2023` e `SF|PLS 186/2018` (marcação gratuita de assento), `SF|PL 3613/2021` (passagens gratuitas a atletas olímpicos/paralímpicos em formação) e `CD|PL 5468/2025`/`CD|PL 3072/2023` (desconto/bilhete do acompanhante para familiares de falecidos e PCD) só apareceram batendo a keyword genérica de aviação — sem a checagem de item 1 essas 8 proposições, todas dispositivos reais do tema, teriam sido perdidas.
3. **"Gratuidade" sozinha é homônimo frequente fora de aviação**: das linhas que bateram por `gratuidade`/`gratuidades`/`passe livre`/`tarifa zero`, boa parte é sobre estacionamento, emissão de carteira de identidade, migração, ciclismo, ferrovias, orçamento/crédito extraordinário, energia elétrica, saúde/SUS genérico e tributário — nada relacionado a transporte aéreo. Reprovadas por domínio alheio ao tema (34 linhas).
4. **Leis de "passe livre"/gratuidade em transporte coletivo (Lei 8.899/94, Estatuto do Idoso) sem menção explícita ao modal aéreo**: várias proposições alteram essas leis de forma genérica ("transporte coletivo interestadual", "sob responsabilidade da União") sem citar `aéreo`/`companhias aéreas` no texto — reprovadas por precaução de escopo (12 linhas), já que a lei-base histórica dessas normas é sobre transporte rodoviário. Mantive aprovadas apenas as que **citam explicitamente** o modal aéreo (ex. `CD|PL 1235/2015`: "no sistema de transporte coletivo interestadual **e nas companhias aéreas**"; `SF|PL 4223/2024`; `CD|PL 391/2024`).
5. **Gratuidade de serviço prestado por companhia aérea a terceiros que não são o passageiro** (`CD|PL 1025/2015`, acompanhamento psicológico gratuito a pilotos/copilotos) foi reprovada — é benefício trabalhista, não gratuidade ao consumidor/cidadão.
6. **Translado gratuito de falecidos custeado pelo poder público** (`CD|PLP 204/2024`, `CD|PL 3171/2025`) foi tratado como dentro do escopo por analogia direta a padrões já confirmados da base manual (tarifa/desconto para famílias de falecidos, ex. `CD|PL 4346/2023`, `CD|PL 2807/2019` "Tarifa Amparo") — mesmo sem a palavra "gratuidade" no texto de um deles, o custeio integral pelo Estado é economicamente equivalente.
7. **Ambiguidade real, decidida a favor do recall**: `CD|PL 4991/2024` (Programa Nacional de Passe Livre para Tratamento de Saúde 60+) e `CD|PL 107/2025` (direitos de PCD no transporte aéreo, sem detalhar o dispositivo) não especificam claramente na ementa se o benefício é gratuidade tarifária, mas se encaixam no padrão recorrente do tema — aprovadas por precaução de recall, registrado aqui como decisão não óbvia.
8. **`CD|RIC 209/2024`** (pedido de informação sobre o programa "Voa Brasil", subsídio governamental a passagens de R$200 para aposentados/estudantes do Prouni) foi aprovado — requerimento inteiramente sobre uma política pública de tarifa social a público específico, mesmo sem citar "gratuidade" na ementa.
9. Nenhuma linha exigiu `LOOP_STOP` (piloto teve 861 linhas, abaixo do teto de 1000).

## Aprovados (68)

CD|PL 107/2025, CD|PL 1075/2025, CD|PL 10833/2018, CD|PL 1127/2022, CD|PL 1235/2015, CD|PL 1252/2019, CD|PL 132/2025, CD|PL 1373/2019, CD|PL 1377/2026, CD|PL 1439/2025, CD|PL 1700/2023, CD|PL 2385/2026, CD|PL 2406/2025, CD|PL 243/2019, CD|PL 2454/2025, CD|PL 2707/2023, CD|PL 2734/2019, CD|PL 2807/2019, CD|PL 306/2019, CD|PL 3072/2023, CD|PL 3073/2019, CD|PL 3085/2023, CD|PL 3171/2025, CD|PL 332/2020, CD|PL 358/2024, CD|PL 3905/2024, CD|PL 391/2024, CD|PL 3910/2015, CD|PL 3912/2019, CD|PL 4346/2023, CD|PL 447/2020, CD|PL 4541/2016, CD|PL 4733/2023, CD|PL 482/2024, CD|PL 4963/2023, CD|PL 4982/2025, CD|PL 4991/2024, CD|PL 5023/2023, CD|PL 5041/2025, CD|PL 5052/2025, CD|PL 5204/2023, CD|PL 5231/2025, CD|PL 5255/2025, CD|PL 5296/2025, CD|PL 5468/2025, CD|PL 5639/2023, CD|PL 5675/2025, CD|PL 584/2025, CD|PL 6511/2019, CD|PL 6552/2016, CD|PL 78/2020, CD|PL 8275/2017, CD|PL 829/2024, CD|PL 8307/2017, CD|PL 8882/2017, CD|PL 9975/2018, CD|PLP 204/2024, CD|RIC 1413/2015, CD|RIC 1644/2023, CD|RIC 209/2024, CD|RIC 3512/2018, SF|PL 2718/2025, SF|PL 3613/2021, SF|PL 4188/2023, SF|PL 4223/2024, SF|PL 624/2025, SF|PLS 124/2017, SF|PLS 186/2018

## Reprovados por padrão (793)

#### 1. Menção genérica a "passagem/passagens aérea(s)", sem dispositivo de gratuidade (582)

Bateram só pela keyword-âncora de aviação, em contexto de regulação geral do setor (milhagem, remarcação, reembolso, bagagem, direito de arrependimento, tarifas), pedidos de informação administrativos (RIC/REQ) ou gastos com viagens oficiais de parlamentares/ministros — nenhum dispositivo de gratuidade/isenção/desconto a público específico. Validado por amostragem dupla (30+25 linhas, zero falso-negativo) descrita no item 1 das observações. Lista completa disponível na planilha piloto (coluna "Motivo da sinalização"); volume alto demais para listar aqui sem repetir a mesma frase-motivo centenas de vezes.

#### 2. "Gratuidade"/"passe livre"/"tarifa zero" em contexto de regulação geral do setor aéreo, sem benefício a público específico (147)

Mesmo padrão do grupo 1, mas com a keyword `gratuidade`/`passe livre` batendo em vocabulário de bagagem, remarcação, milhagem, reembolso ou tarifas genéricas — não concede gratuidade/isenção a ninguém, apenas regula o setor. Lista completa na planilha piloto.

#### 3. Gratuidade/passe livre restrito a transporte terrestre/rodoviário/urbano, sem menção ao modal aéreo (12)

CD|PL 1056/2015, CD|PL 1255/2015, CD|PL 7241/2017, CD|PL 7953/2017, CD|PL 8496/2017, CD|PL 5510/2019, CD|PL 9/2020, CD|PL 4845/2020, CD|PL 1701/2024, CD|PL 1705/2025, CD|PDL 16/2024, SF|PL 2188/2019 — ver item 4 das observações.

#### 4. Gratuidade/isenção em domínio totalmente alheio à aviação (34)

Estacionamento (`CD|PL 1062/2015`, `CD|PL 2779/2015`, `CD|PL 3222/2015`, `CD|PL 6207/2016`, `CD|PL 8427/2017`, `CD|PL 1235/2020`, `CD|PL 1581/2023`, `CD|PL 6947/2025`), documentos civis/migração (`CD|PL 2311/2015`, `CD|PL 2516/2015`, `CD|PL 10892/2018`, `CD|PL 5501/2020`, `CD|PL 719/2022`), ciclismo/ferrovias/mobilidade urbana (`CD|PL 1155/2015`, `CD|PL 3754/2021`, `CD|PL 3278/2021`, `CD|PL 4968/2023`), orçamento/crédito extraordinário/LDO (`CD|MPV 759/2016`, `CD|PLV 12/2017`, `CD|MPV 839/2018`, `CD|MPV 1218/2024`, e os vetos correspondentes `CN|VET 1/2015`, `CN|VET 5/2015`, `CN|VET 64/2015`, `CN|VET 12/2017`, `CN|VET 23/2017`, `CN|VET 59/2020`, `CN|VET 44/2021`, `CN|VET 67/2021`, `CN|VET 8/2026`, `CN|VET 26/2026`, `CN|VET 30/2026`), saúde/SUS genérico e tributário (`CD|PL 461/2019`, `CD|PL 2575/2019`, `CD|PL 3176/2023`, `CD|PL 1527/2026`, `CD|PL 2116/2026`, `CD|PL 3279/2026`, `SF|PLP 274/2020`), diversos (`CD|PL 206/2020`, `CD|PL 748/2021`, `CD|PL 1367/2021`, `CD|PL 3628/2025`, `CD|PL 5357/2025`, `CD|PL 3733/2026`, `CD|PL 3911/2026`, `SF|PEC 67/2015`, `SF|PLS 352/2018`, `SF|PLS 353/2018`, `SF|PLS 354/2018`, `CD|PL 1315/2026`, `CD|RIC 843/2019`, `CD|MSC 369/2019`).

#### 5. Viagem oficial de parlamentar/ministro (licença, missão, gastos) — homônimo administrativo (10)

CD|RIC 3061/2024, CD|RIC 1019/2025, CD|RIC 7599/2025, SF|REQ 293/2021, SF|REQ 294/2022, SF|REQ 395/2022, SF|REQ 592/2022, SF|REQ 457/2023, SF|REQ 423/2024, CD|RIC 3513/2018.

#### 6. Casos individuais (8)

| Chave Proposição | Motivo |
|---|---|
| CD|PL 1025/2015 | Gratuidade é benefício trabalhista a pilotos/copilotos (empregados), não ao passageiro/cidadão. |
| CD|PL 9225/2017 | Isenção é de IPI na compra de automóveis, sem relação com transporte aéreo. |
| CD|PL 2207/2019 | Mesmo texto do anterior (duplicata em anos diferentes) — IPI automóveis, não aviação. |
| CD|PL 5237/2023 | Isenção de cobrança restrita a ônibus intermunicipais/interestaduais, exclui expressamente o aéreo. |
| CD|PL 3815/2019 | Trata de proximidade de assento entre menor e acompanhante (acomodação), não gratuidade. |
| CD|PL 1883/2025 | Infraestrutura de acessibilidade em aeroporto (plataformas/fingers), não gratuidade tarifária. |
| CD|PL 1914/2025 | Reduz limiar de atraso para direito a hospedagem/assistência — não é gratuidade de passagem. |
| SF|REQ 43/2019 | Audiência pública sobre múltiplos temas (preço de passagens, bagagem, abertura de mercado) — menção incidental, não inteiramente sobre gratuidade. |

## Gaps registrados (não corrigidos nesta sessão)

- 6 proposições `MPOR` e 2 `INC` da base manual confirmada não são alcançáveis por `main.py` (tipos fora do escopo de consulta) — gap estrutural já documentado em HANDOFF §5.
- `CD|PL 3641/2012` (base manual) não apareceu no piloto — possivelmente fora do período coberto pelo cache atual; não investigado a fundo por custo.
