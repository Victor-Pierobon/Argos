# Indicação de Diretor

**Resultado: 753 candidatos → 11 aprovados (~1,5%).**

## Filtro usado

`--exigir-anac`. Testado primeiro com `--exigir-aviacao` (o padrão preferido, HANDOFF §3-A): saiu
com 4030 linhas, acima do teto de 1000 do circuito de segurança (`LOOP_STOP` disparado numa sessão
anterior). Trocado para `--exigir-anac` a pedido do usuário — reduziu para 753 linhas.

## Gap conhecido: mensagens de sabatina (MSF) fora de escopo

As 3 sabatinas da base manual (`SF|MSF 37/2025`, `SF|MSF 89/2024`, `SF|MSF 88/2024`) — o próprio ato
de indicação de diretor à aprovação do Senado (art. 52, IV, CF) — **não aparecem nos candidatos**.
`MSF` não está entre os tipos consultados no Senado (`config/settings.py`); confirmado ao vivo que a
API devolve esses registros normalmente (ex.: `SF|MSF 2/2025`, sabatina de embaixador), mas o
pipeline nunca os busca. Mesmo padrão de gap estrutural do HANDOFF §5 (REQ/OFC/RQS), porém parcial:
os **requerimentos de informação sobre** as sabatinas (tipo `RIC`, Câmara) foram encontrados
normalmente e aprovados abaixo. Decisão do usuário: não adicionar `MSF` ao escopo agora — pendência
registrada para quando o pipeline for revisitado.

## Pré-filtro validado (zero falso-negativo)

Do texto completo, **84% dos 753 candidatos** bateram só nas keywords genéricas `anac` (351) ou
`presidente, anac` (283) — nenhuma delas mencionando "nomeação"/"sabatina" em lugar nenhum do texto.
Amostragem confirmou ruído quase total: `anac` sozinho pega qualquer PL que cite a agência de
passagem (drones, bagagem, tarifa); `presidente` colide com "Presidência da República/Câmara/Comissão"
no texto integral (assinatura, epígrafe), não com "presidente da ANAC". Validado contra os 4 achados
reais da base manual encontráveis no escopo atual (`CD|RIC 5221/2025`, `5233/2025`, `5234/2025`,
`6401/2025`) — todos os 4 têm a keyword `nomeacao`/`nomeacoes` no debug, nenhum cai só em
`anac`/`presidente`. Pré-filtro aplicado: exigir pelo menos uma de `nomeação`, `nomeações`,
`sabatina`, `sabatinas`, `indicação de diretor`, `indicações de diretor` no debug. Reduziu para 32
candidatos revisados linha a linha; os outros 721 reprovados em bloco.

## Falso-positivos agrupados por padrão

- **Genérico (721)**: só keyword `anac` ou `presidente`+`anac`, sem nenhum termo de indicação de
  dirigente — objeto real é outro assunto de aviação/ANAC (bagagem, tarifa, drones, resoluções da
  ANAC sobre outros temas) ou "presidente" bate em trecho protocolar (Presidência da
  República/Câmara/Comissão), não na ANAC.
- **Mensagens de acordo bilateral (9)**: `CD|MSC 459/2016`, `587/2018`, `393/2019`, `36/2020`,
  `520/2021`, `443/2023`, `39/2024`, `62/2024`, `866/2025` — "nomeação"/"presidente" batem no trecho
  protocolar padrão de submissão do acordo pelo Presidente da República ao Congresso.
- **Previdência complementar (2)**: `SF|PLS 10/2015`, `361/2015` — alteram a Lei 12.154/2009 (PREVIC),
  objeto totalmente diverso, não citam a Lei da ANAC nem agências reguladoras em geral.
- **Comitê Gestor do IBS / reforma tributária (2)**: `CD|PLP 108/2024`, `CN|VET 8/2026` — regras de
  indicação de membros do comitê gestor tributário, sem relação com ANAC.
- **ANPD (2)**: `CD|MPV 1317/2025`, `CD|PLV 13/2025` — estrutura de cargos da Autoridade Nacional de
  Proteção de Dados, agência diferente.
- **Outros (6)**: `CD|RIC 2750/2017` (concurso público no Ministério do Planejamento), `CD|RIC
  3603/2024` (corte orçamentário de agências reguladoras em geral), `CD|PLP 281/2019` (resolução de
  instituições ligadas a BC/CVM/SUSEP), `SF|PLS 299/2015` (crime de responsabilidade genérico por
  atraso de nomeação, sem citar a ANAC), `SF|PLS 387/2015` (normas de direito financeiro/orçamentos),
  `CN|VET 4/2015` (veto a desoneração de PIS/COFINS) — keyword bateu incidentalmente em texto sem
  relação com indicação de diretor da ANAC.

## Aprovados (11)

- `CD|RIC 5221/2025`, `5233/2025`, `5234/2025`, `6401/2025` — requerimentos de informação sobre a
  indicação de Antonio Mathias Nogueira Moreira para diretor da ANAC (2025), já na base manual.
- `CD|PL 4737/2024` — altera a Lei 11.182/2005 para vedar nomeação/designação para presidência,
  direção ou gerência da ANAC de pessoa com determinado histórico nos últimos 10 anos — dispositivo
  direto sobre regra de indicação de diretor da ANAC.
- `CD|PL 2910/2015`, `CD|PL 6621/2016`, `CN|VET 23/2019` (veto parcial ao PL 6621/2016) — "Lei Geral
  das Agências Reguladoras", altera nominalmente a Lei 11.182/2005 (ANAC) junto com as demais leis
  setoriais, regulando gestão/controle social/processo decisório dos dirigentes.
- `SF|PLS 495/2015` — mesmo padrão, altera nominalmente a Lei 11.182/2005 junto com as leis das demais
  agências, para ampliar autonomia/poderes de regulação.
- `SF|PL 4562/2020`, `SF|PDL 343/2020` — alteram/discutem a Lei 9.986/2000 (substituição de dirigentes
  de agências reguladoras em vacância/impedimento); texto integral do PDL 343/2020 cita
  nominalmente o art. 16 da Lei 11.182/2005 (ANAC) como exemplo de aplicação.

## Estado

`config/keywords.json["Indicação de Diretor"]["status"] = "concluido"`, `CHECKLIST_TEMAS.md` marcado
`[x]`. 11 linhas mescladas na Definitiva, dedup por `(Chave Proposição, Tema)`.
