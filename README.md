# Enquadramentos da inteligência artificial no trabalho em meios noticiosos portugueses

**Dissertação — MSc Business Analytics (ISCTE)**  
**Orientação:** Prof.ª Luísa Domingues e Prof. Ricardo Abreu  
**Tema:** oportunidades, riscos e competências na representação noticiosa da IA e do trabalho.

> **Estado: Fase 1 — auditoria de um levantamento exploratório.** Os 127 registos são **notícias candidatas** e não constituem um corpus validado. O programa não verifica websites em tempo real, não obtém textos integrais, não calcula enquadramentos a partir de títulos e não avalia direitos automaticamente.

## O que já faz este projeto

- Importa o catálogo de 127 notícias e **9 colunas**, sem bibliotecas externas, usando apenas Python 3.10+.
- Cria uma base **SQLite**, com tabelas `artigos`, `paragrafos` e `anotacoes`.
- Preserva anotações já introduzidas ao atualizar metadados de artigos existentes.
- Identifica datas em falta, formatos a rever e coincidências de URLs ou títulos. A revisão de notícias sobre o mesmo evento continua a exigir comparação humana.
- Calcula cobertura exploratória **por fonte × ano** e **por fonte × mês**.
- Gera CSVs de revisão manual e JSON de resumo, sem declarar os textos verificados.
- Inclui testes automatizados para as operações principais.

## Começar (macOS, Linux ou Windows)

1. Descarregar e descompactar o projeto numa pasta do computador.
2. Abrir o terminal nessa pasta.
3. Verificar que o Python está instalado: `python3 --version` (no Windows, pode ser `py --version`).
4. Executar:

```bash
python3 -m pipeline.cli tudo
python3 -m unittest discover -s tests -v
```

No Windows, trocar `python3` por `py` se necessário:

```powershell
py -m pipeline.cli tudo
py -m unittest discover -s tests -v
```

Os ficheiros gerados estarão em:

```text
data/processed/corpus_ia_trabalho.sqlite
outputs/auditoria_candidatos.csv
outputs/cobertura_por_ano.csv
outputs/cobertura_por_mes.csv
outputs/grupos_possiveis_duplicados.csv
outputs/resumo_auditoria.json
```

**Não é necessário instalar pandas neste primeiro passo.** O catálogo original está em `data/raw/catalogo_candidatos_127.csv`. O CSV foi simplificado para manter apenas as primeiras nove colunas, terminando em `Temas potenciais (não validados)`. A partir de `Grupo de estudo/evento` (inclusive), todas as colunas foram removidas. Os estados de verificação devem ser registados separadamente, sem alterar este catálogo de candidatos.

## Estrutura do repositório

```text
pipeline/                 Código da importação e auditoria
  core.py
  cli.py
data/raw/                 Catálogo recebido; metadados candidatos
  catalogo_candidatos_127.csv
data/processed/           Base SQLite (gerada, NÃO publicada)
docs/                     Protocolo, livro de códigos e decisões
outputs/                  Relatórios reproduzíveis (gerados)
reports/                  Síntese da auditoria inicial
tests/                    Testes automáticos
.github/workflows/        CI para correr os testes
```

## Interpretar corretamente os resultados

- `Data de publicação` é a **data registada no levantamento**, não uma data comprovada por uma auditoria independente.
- `ano_registado` é preliminar; notícias com mês desconhecido não entram em gráficos mensais como se a cobertura fosse zero.
- Notícias sobre o mesmo acontecimento **não são necessariamente textos duplicados**. A auditoria automática só compara URLs e títulos; não elimina artigos sem revisão humana.
- O enquadramento dominante humano ainda está por anotar e será guardado na tabela `anotacoes`, **não no CSV de candidatos**. Os `Temas potenciais` não são rótulos validados.
- O tratamento de dados e eventual mineração de texto dependem de **permissões e da avaliação jurídica aplicável**.
- Não guardar nem publicar textos integrais de notícias sem uma base legal/autorizações apropriadas.
- O corpus e a amostra anotada só serão definidos em articulação com os orientadores.

## Próximas tarefas

1. Auditar URLs, datas de publicação, formato e direitos, dando prioridade a anos e fontes mal cobertos.
2. Aprovar critérios de inclusão/exclusão e normalização dos nomes dos meios.
3. Elaborar e testar o manual de codificação (frame dominante/artigo; presença por parágrafo; atores).
4. Fazer anotação humana independente numa subamostra e medir concordância.
5. Só depois: separar dados por **artigo** para treino/teste e testar TF-IDF, Albertina e LLM local, se viáveis.

Consulta `docs/protocolo_corpus.md`, `docs/livro_codigos_v0.md` e `docs/plano_etapas.md`.

## Publicação no GitHub

Recomenda-se **repositório privado** até esclarecer direitos e partilha. O ficheiro `.gitignore` exclui bases geradas, eventuais textos privados, saídas automáticas e credenciais. O catálogo contém **apenas metadados** e ainda exige validação.

**Investigação académica em desenvolvimento; não divulgar resultados descritivos como inferência sobre toda a imprensa portuguesa.**
