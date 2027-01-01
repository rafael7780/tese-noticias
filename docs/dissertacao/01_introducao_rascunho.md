# Capítulo 1 — Introdução (rascunho de trabalho, versão 0.1)

**Dissertação:** Enquadramentos da inteligência artificial no trabalho em meios noticiosos portugueses: oportunidades, riscos e competências

> **Estado do texto:** rascunho para discussão com a Prof.ª Luísa Domingues e o Prof. Ricardo Abreu. Não contém resultados empíricos finais. As referências deverão ser confirmadas e integradas na revisão bibliográfica sistematizada.

## 1.1. Contextualização e relevância

A crescente utilização de sistemas de inteligência artificial (IA), incluindo ferramentas de IA generativa, tem vindo a intensificar o debate sobre o futuro do trabalho. A possibilidade de automatizar tarefas, apoiar processos de decisão e criar novas formas de produção e organização profissional é frequentemente apresentada em paralelo com preocupações relativas à substituição de funções, à desigualdade e à necessidade de novas competências.

Considero que os meios noticiosos desempenham um papel relevante na forma como estas transformações são apresentadas ao público. Uma notícia pode destacar sobretudo os ganhos de produtividade associados à IA, os riscos para determinadas profissões ou as necessidades de formação dos trabalhadores. Estes elementos não são mutuamente exclusivos: podem coexistir numa mesma peça jornalística, embora nem sempre recebam a mesma atenção.

Por essa razão, pretendo estudar o **enquadramento mediático** da IA no contexto laboral, em vez de reduzir as notícias a uma classificação de sentimento positivo ou negativo. Parto da noção de framing como seleção e destaque de determinados aspetos de uma realidade, conceito que procurarei fundamentar na literatura, nomeadamente em Entman (1993). A análise de conteúdo permitirá operacionalizar estes enquadramentos através de categorias explícitas e regras de codificação reprodutíveis.

## 1.2. Problema de investigação

O problema central desta dissertação consiste em compreender **como meios noticiosos portugueses selecionados apresentam os efeitos da IA sobre o trabalho** e como essa representação varia entre fontes e ao longo do tempo.

Pretendo analisar três dimensões principais: **oportunidades**, incluindo produtividade, inovação e criação de funções; **riscos**, como substituição de tarefas, insegurança laboral e desigualdades; e **competências**, incluindo formação, requalificação e referências à literacia em IA. Estas dimensões descrevem aquilo que é salientado nas notícias. Não constituem uma medição direta das competências dos trabalhadores nem das opiniões dos leitores.

A investigação procurará ainda ultrapassar uma dificuldade identificada no mini-piloto inicial: quando se assinala apenas a presença ou ausência de cada dimensão ao nível da notícia, muitos artigos podem receber os mesmos rótulos. Para obter uma caracterização mais discriminante, pretendo experimentar a identificação de um **enquadramento dominante por artigo**, a **presença de enquadramentos por parágrafo** e a **identificação dos atores ou fontes citadas**.

O contributo da dissertação não será pressupor que nunca se estudou a cobertura mediática da IA, mas investigar se a conjugação deste objeto delimitado, de uma codificação verificável, de modelos de classificação textual e de uma análise temporal oferece resultados úteis e metodologicamente sólidos. A originalidade efetiva será confirmada após a revisão crítica dos estudos publicados.

## 1.3. Questões de investigação

Formulo, provisoriamente, as seguintes questões:

**QI1.** Como são representadas as oportunidades, os riscos e as competências associados à IA no trabalho em meios noticiosos portugueses selecionados, e como evoluem estes enquadramentos ao longo do período efetivamente coberto pelo corpus?

**QI2.** Em que medida diferentes métodos de classificação textual — modelos de referência baseados em TF-IDF, um modelo linguístico para português e, se viável, um LLM local — conseguem reproduzir as categorias definidas e validadas por anotação humana?

**QI3.** Que diferenças descritivas se observam entre meios e atores citados e, de forma exploratória, que variações temporais coincidem com acontecimentos relevantes para o debate sobre IA e trabalho?

Estas questões serão discutidas com os orientadores e ajustadas, se necessário, após a auditoria do corpus. Qualquer associação temporal será apresentada como **descritiva**, sem inferência causal.

## 1.4. Objetivos

O objetivo geral da dissertação é **caracterizar e analisar longitudinalmente os enquadramentos da IA no trabalho em notícias portuguesas selecionadas, recorrendo a técnicas de análise de conteúdo e de processamento de linguagem natural**.

Para o concretizar, pretendo:

1. Construir e documentar um corpus de notícias, verificando fontes, datas, elegibilidade, cobertura e condições de utilização dos textos.
2. Desenvolver um livro de códigos fundamentado para distinguir oportunidades, riscos e competências, contemplando o enquadramento dominante da notícia, a classificação por parágrafo e os atores citados.
3. Criar uma amostra de referência anotada manualmente e avaliar a consistência das decisões, recorrendo, quando possível, a uma segunda anotação independente.
4. Implementar e comparar métodos de classificação textual com avaliação em dados não utilizados no treino e análise dos erros por categoria.
5. Examinar a evolução temporal e as diferenças entre fontes, tendo em conta a cobertura do corpus e a incerteza dos classificadores.
6. Desenvolver um protótipo de dashboard que permita explorar indicadores agregados e documentados, com potencial utilidade para o Observatório da Literacia em Inteligência Artificial.

## 1.5. Estratégia metodológica

Adotarei um desenho quantitativo e longitudinal de análise de conteúdo noticioso, complementado por procedimentos de validação conceptual e humana. A primeira fase será dedicada à recolha e auditoria dos metadados. O catálogo exploratório inicial inclui **127 notícias candidatas**, mas estas ainda não constituem 127 observações elegíveis e validadas. A escolha definitiva das fontes, do período e da unidade textual dependerá da disponibilidade e da qualidade dos dados.

Após delimitar o corpus, pretendo testar o livro de códigos em notícias e parágrafos. As anotações humanas servirão de referência para os modelos automáticos. Como ponto de partida, compararei estratégias de classificação lexical e modelos supervisionados com TF-IDF. Em função dos recursos disponíveis, procurarei incluir um transformer treinado para português europeu e avaliar um LLM aberto, utilizado localmente em zero-shot ou few-shot.

A avaliação será realizada com separação adequada entre treino e teste, agrupando os parágrafos de um mesmo artigo e evitando a passagem de textos duplicados entre conjuntos. Serão reportadas métricas como precisão, recall e F1 por categoria, bem como uma análise de erros. Não tratarei o desempenho automático como prova de validade conceptual das categorias.

Por fim, calcularei indicadores temporais por fonte e período, distinguindo variações reais no corpus das alterações provocadas por lacunas de cobertura. Os resultados serão comunicados através de tabelas, gráficos e um dashboard exploratório.

## 1.6. Contributos e limitações previstos

Pretendo produzir quatro tipos de contributos: **conceptual**, através de uma taxonomia de enquadramentos; **empírico**, através da descrição de notícias portuguesas sobre IA e trabalho; **metodológico**, através da documentação do corpus, da anotação e dos classificadores; e **aplicado**, através de indicadores e visualizações para o Observatório.

Reconheço, desde o início, limites importantes: as fontes selecionadas não representam necessariamente toda a imprensa portuguesa; a disponibilidade histórica de notícias pode ser desigual; os textos estão sujeitos a direitos de autor e condições de acesso; a codificação humana contém juízos interpretativos; e os modelos automáticos podem produzir erros diferenciados por categoria. Vou documentar estes limites e evitar generalizações que os dados não permitam sustentar.

## 1.7. Organização provisória da dissertação

Depois desta introdução, apresentarei a revisão de literatura sobre enquadramento mediático, IA e trabalho, competências e métodos computacionais de análise de notícias. Em seguida, detalharei a metodologia, incluindo o corpus, o protocolo de recolha, o livro de códigos, a anotação e os modelos. O capítulo de resultados apresentará a caracterização do corpus, a validação da anotação, o desempenho dos modelos e a análise temporal. Finalmente, discutirei os resultados à luz da literatura, apresentarei as limitações e sintetizarei os contributos e as conclusões.

---

### Trabalho ainda necessário antes de transformar este rascunho em versão final

- Confirmar a redação das questões de investigação com os dois orientadores.
- Concluir a pesquisa bibliográfica e verificar as referências individualmente.
- Fixar as fontes, a janela temporal e as unidades de análise após a auditoria.
- Descrever apenas procedimentos efetivamente executados quando a metodologia estiver concluída.
- Substituir referências a contributos previstos por resultados demonstrados, apenas depois de obter a evidência empírica.
