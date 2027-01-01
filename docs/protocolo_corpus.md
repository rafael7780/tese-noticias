# Protocolo de constituição do corpus — versão 0.1 (a validar)

## 1. Objeto e unidade de análise

Nesta dissertação, pretendo estudar notícias online publicadas em **meios noticiosos portugueses selecionados** sobre inteligência artificial e trabalho. Considero temas como emprego, profissões, organização do trabalho, produtividade profissional, formação e competências. A unidade principal será o **artigo noticioso**; quando houver texto autorizado, poderei analisar também os parágrafos.

Não pretendo medir opiniões dos leitores nem níveis efetivos de literacia em IA.

## 2. Critérios provisórios que proponho

**Inclusão:** vou considerar notícias em português, de fonte jornalística identificável, com ligação substantiva tanto à IA como ao trabalho e com URL e data de publicação rastreáveis.

**Revisão ou exclusão:** vou reexaminar artigos sem ligação ao trabalho, publicidade, opinião, formatos áudio sem transcrição suficiente, textos de agência efetivamente duplicados e notícias fora do período aprovado. As entrevistas e os especiais não serão excluídos sem uma decisão metodológica fundamentada.

**Período:** darei prioridade a **2023–2026** e considerarei anos anteriores se encontrar cobertura histórica comparável. Não fixarei o período definitivo antes de confirmar a viabilidade dos dados com os orientadores.

## 3. Como vou validar os registos

Para cada artigo, pretendo verificar e registar separadamente:

- Identificador, fonte, título, URL e tipo editorial;
- Data efetiva de publicação e, se existir, data de captura no Arquivo.pt;
- Relação com a IA e o mercado de trabalho;
- Disponibilidade de texto integral, lead ou título;
- Condições de armazenamento, mineração e divulgação;
- Existência de duplicação real de conteúdo ou apenas cobertura do mesmo acontecimento;
- Decisão de inclusão, justificação, responsável e data da verificação.

Não colocarei estes campos suplementares no CSV original de candidatos: vou registá-los num ficheiro/tabela própria de auditoria.

## 4. Auditoria inicial

Executo `python3 -m pipeline.cli tudo` e analiso os resultados em `outputs/auditoria_candidatos.csv`. Começarei pelos alertas `DATA_COMPLETA_EM_FALTA`, `FORMATO_REVER`, `URL_REPETIDA` e `TITULO_NORMALIZADO_REPETIDO`.

Interpreto os alertas como **prioridades de verificação**, nunca como exclusões automáticas. A falta de registos num mês poderá refletir uma pesquisa incompleta ou falhas do arquivo.

## 5. Arquivo.pt

Pretendo testar a pesquisa histórica do Arquivo.pt e distinguir a **data de publicação** da **data de captura**. A existência de uma página arquivada não constitui autorização automática para reutilizar o texto.

Documentação técnica: https://arquivo.pt/api-docs/.

## 6. Ponto de decisão G1

Vou apresentar aos orientadores uma matriz fonte × mês, a proporção de datas verificadas, o número de artigos elegíveis, os formatos disponíveis, as condições de utilização e eventuais duplicados. Com base nestes resultados, definirei as fontes, o período e a unidade textual a utilizar.

## 7. Estrutura atual do catálogo

Optei por manter no ficheiro `data/raw/catalogo_candidatos_127.csv` **apenas 9 colunas**, terminando em `Temas potenciais (não validados)`. Removi `Grupo de estudo/evento` e todas as colunas seguintes, sem eliminar nenhuma das 127 notícias candidatas.

Esta simplificação **não significa que as datas, os direitos ou os enquadramentos já estejam validados**. Vou registar essas verificações em tabelas distintas, preservando a rastreabilidade das decisões.
