# Síntese da minha auditoria exploratória — 1 de janeiro de 2027

Utilizei o pipeline Python para produzir uma primeira auditoria **automática dos metadados** registados em `data/raw/catalogo_candidatos_127.csv`. Esta operação não equivale a uma verificação humana das páginas noticiosas.

| Indicador | Valor |
|---|---:|
| Registos candidatos | 127 |
| Designações de fonte distintas | 11 |
| Registos com data completa (registada, não verificada) | 71 |
| Registos sem data completa | 56 |
| Registos sem ano registado | 28 |
| Formatos a rever (opinião/entrevista/premium/áudio/especial) | 12 |
| Grupos de mesmo estudo/evento | Não contabilizados: coluna removida |
| Datas comprovadas por revisão humana | 0 |
| Elegibilidades confirmadas | 0 |
| Direitos de mineração confirmados | 0 |
| Textos integrais incluídos neste repositório | 0 |

**Interpretação que faço destes resultados:** reuni um conjunto útil de candidatos, mas ainda não tenho 127 notícias validadas. As onze designações de fonte poderão incluir subdivisões do mesmo meio e exigem uma normalização fundamentada.

Por decisão de organização, retirei do catálogo a coluna `Grupo de estudo/evento` e todas as seguintes. O pipeline continua a comparar URLs e títulos, mas deixei de produzir grupos por acontecimento sem dados adequados. Não removi automaticamente nenhuma notícia.

Para reproduzir os indicadores, executo `python3 -m pipeline.cli tudo`. Vou rever os resultados antes de os utilizar na dissertação.
