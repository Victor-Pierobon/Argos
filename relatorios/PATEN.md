# Relatório — Tema PATEN

## Resumo

- Flag usada: `--exigir-aviacao`
- Candidatos brutos: 9 (Câmara) + 17 (Senado/Congresso) → 2 (Câmara) + 1 (Senado) após filtro de aviação
- Piloto gerado: 3 linhas
- **Aprovados: 0** | Reprovados: 3

## Motivo da reprovação (único padrão, cobre as 3 linhas)

**Colisão de homônimo.** A sigla "PATEN" batida pelas 3 proposições não é o tema ANAC (Programa de
Atenção Especial / passageiro com necessidade especial), e sim o **Programa de Aceleração da
Transição Energética** — uma lei de incentivo a combustíveis/royalties, sem qualquer relação com
aviação civil ou atendimento a passageiros. As ementas são inequívocas quanto a isso (energia,
bioenergia, alteração de leis de royalties de petróleo). Nenhuma das keywords descritivas do tema
("programa de atenção especial", "passageiro com necessidade especial") bateu em nenhuma linha — o
único termo batido foi a sigla literal "PATEN" (ver coluna de debug), confirmando que é colisão de
acrônimo, não falso-positivo de contexto.

Chaves reprovadas: `CD|PL 5174/2023`, `CD|PL 2275/2026`, `CN|VET 8/2025`.

## Observações

- Resultado de 0 aprovados é esperado, não implausível: o universo de candidatos já era pequeno (9+17)
  e reduziu ainda mais com o filtro de aviação; as 3 linhas restantes são inteiramente a mesma colisão
  de sigla, não uma falha de recall. Nenhuma keyword descritiva do tema (fora a sigla) apareceu em
  nenhum candidato do universo bruto.
- Nada foi mesclado na Definitiva (0 aprovados).
