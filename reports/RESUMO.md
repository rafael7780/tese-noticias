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
| Grupos de mesmo estudo/evento | Não contabilizados: coluna removida do catálogo |
| Datas comprovadas por auditoria humana | 0 |
| Elegibilidades confirmadas | 0 |
| Direitos de mineração confirmados | 0 |
| Textos integrais incluídos neste projeto | 0 |

**Interpretação:** não são 127 notícias validadas. Os números indicam o estado do levantamento e as prioridades de revisão. As 11 designações de fonte podem incluir subdivisões do mesmo meio (por exemplo, RTP/RTP Mundo e DN/Dinheiro Vivo) e deverão ser normalizadas mediante decisão fundamentada.

A coluna `Grupo de estudo/evento` e todas as colunas seguintes foram eliminadas do CSV por pedido do investigador. A deteção automática passa a considerar apenas coincidências de URL ou título normalizado; notícias diferentes sobre um mesmo acontecimento exigem inspeção manual. O programa não eliminou nenhum artigo.

Reproduzir: `python3 -m pipeline.cli tudo`.
