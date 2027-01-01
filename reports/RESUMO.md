# Auditoria inicial — 1 de janeiro de 2027

O pipeline foi executado sobre o catálogo exploratório recebido (`data/raw/catalogo_candidatos_127.csv`).

| Indicador | Valor |
|---|---:|
| Registos candidatos | 127 |
| Designações de fonte distintas | 11 |
| Registos com data completa (registada, não verificada) | 71 |
| Registos sem data completa | 56 |
| Registos sem ano registado | 28 |
| Formatos a rever (opinião/entrevista/premium/áudio/especial) | 12 |
| Grupos de possíveis mesmos estudos/acontecimentos | 4 |
| Datas comprovadas por auditoria humana | 0 |
| Elegibilidades confirmadas | 0 |
| Direitos de mineração confirmados | 0 |
| Textos integrais incluídos neste projeto | 0 |

**Interpretação:** não são 127 notícias validadas. Os números indicam o estado do levantamento e as prioridades de revisão. As 11 designações de fonte podem incluir subdivisões do mesmo meio (por exemplo, RTP/RTP Mundo e DN/Dinheiro Vivo) e deverão ser normalizadas mediante decisão fundamentada.

Os 4 grupos de evento sugerem **verificar possível conteúdo repetido**, mas não implicam que existam 4 duplicados. O programa não eliminou nenhum artigo.

Reproduzir: `python3 -m pipeline.cli tudo`.
