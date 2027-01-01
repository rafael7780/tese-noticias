# Protocolo de constituição do corpus — versão 0.1 (a aprovar)

## 1. Objeto e unidade

Unidade principal: notícia online em **meios noticiosos portugueses selecionados** sobre o impacto da IA no emprego, organização do trabalho, produtividade profissional, profissões ou competências/formação profissional. Não mede atitudes dos leitores nem níveis de literacia da população.

## 2. Critérios provisórios

**Candidato a incluir:** notícia em português, fonte jornalística identificável, referência substantiva à IA **e** consequências ou competências relacionadas com o trabalho, data e URL rastreáveis.

**Rever/excluir conforme protocolo definitivo:** artigo só sobre IA sem relação com trabalho; publicidade; opinião; áudio com texto insuficiente; duplicação de peça de agência; notícia fora do âmbito temporal aprovado. A entrevista e o especial requerem decisão explícita — não excluir automaticamente.

**Período:** prioritariamente 2023–2026, aberto a extensão histórica se houver cobertura justificável. A orientadora sugeriu não fixar o período no título até validação de dados.

## 3. Colunas a confirmar manualmente

- ID, fonte/edição, título literal, autor/editoria quando disponível, URL original.
- Data **de publicação** comprovada no site ou documento original; data de captura do Arquivo.pt anotada **separadamente**.
- Tipo editorial; ligação à IA e ao trabalho; extensão do texto disponível.
- Idioma, país/contexto da notícia e meio português que a publicou.
- Estado do acesso e condição/licença para armazenamento/mineração e divulgação.
- Identificador de notícias potencialmente repetidas (mesma agência/texto) e de artigos **diferentes** sobre o mesmo evento.
- Decisão de inclusão; motivo documentado; responsável e data da verificação.

## 4. Auditoria inicial

Executar `python3 -m pipeline.cli tudo`. Abrir `outputs/auditoria_candidatos.csv` e validar começando pelos itens com `DATA_COMPLETA_EM_FALTA`, `FORMATO_REVER`, `URL_REPETIDA` e `TITULO_NORMALIZADO_REPETIDO`.

O programa só identifica **alertas**. Nenhum alerta constitui exclusão automática. A ausência de registos num mês não prova ausência de notícias: pode representar cobertura histórica inexistente ou pesquisa incompleta.

## 5. Arquivo.pt

Se autorizado e tecnicamente possível, testar pesquisa histórica no Arquivo.pt, preservando URL original, data de captura e data de publicação separadas. A presença de uma captura não autoriza por si só a reutilização irrestrita de texto. Documentação: https://arquivo.pt/api-docs/.

## 6. Ponto de decisão G1

Apresentar a docentes: matriz fonte×mês, n.º de artigos rastreáveis e elegíveis, género editorial, percentagem de datas comprovadas, estado de acesso, situação jurídica e duplicados. Decidir fontes/períodos/unidade textual. Sem cobertura suficiente, rever o desenho.

## 7. Catálogo simplificado (2027-01-01)

O ficheiro `data/raw/catalogo_candidatos_127.csv` contém apenas as 9 colunas até `Temas potenciais (não validados)`, inclusive. A coluna `Grupo de estudo/evento` e todas as posteriores foram removidas. As verificações de elegibilidade, direitos de utilização, proveniência e anotação humana devem ser mantidas em registos separados. A ausência desses campos no catálogo **não equivale a validação**. Identificar vários artigos sobre o mesmo evento requer agora comparação manual.
