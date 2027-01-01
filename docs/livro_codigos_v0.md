# Livro de códigos — proposta v0.1 (por validar)

Pretendo discutir e validar esta proposta com a Prof.ª Luísa Domingues e o Prof. Ricardo Abreu. Ainda **não atribuí rótulos humanos validados** às 127 notícias candidatas.

## A. Enquadramento dominante por artigo

Para cada notícia cujo texto esteja disponível em condições adequadas, pretendo identificar o enquadramento que recebe maior destaque:

- **Oportunidade:** a IA surge principalmente associada a produtividade, inovação, melhoria de tarefas, novas profissões ou criação de emprego.
- **Risco:** a IA é enquadrada principalmente como fonte de substituição laboral, precariedade, desigualdades ou outros impactos negativos no trabalho.
- **Competências:** a notícia enfatiza sobretudo formação, requalificação, aprendizagem ou literacia para usar IA profissionalmente.
- **Misto/sem dominante:** dois ou mais enquadramentos recebem atenção comparável; precisarei de testar regras e exemplos.
- **Indeterminado:** o texto disponível não permite uma decisão suficientemente fundamentada.

**Critério que proponho testar:** analisar o título, o lead, o desenvolvimento da notícia, as citações destacadas e a conclusão. Não vou escolher o enquadramento dominante apenas pela contagem de palavras ou parágrafos.

## B. Presença por parágrafo

Em cada parágrafo, pretendo registar a presença de três dimensões: `oportunidade`, `risco` e `competencias`.

Usarei provisoriamente `1` para presença, `0` para ausência e `NA` para texto indisponível ou decisão impossível. Um parágrafo poderá receber mais de um rótulo. Ao dividir os dados para treino/teste, manterei os parágrafos de um mesmo artigo no mesmo conjunto.

## C. Meio noticioso e fonte/ator

Vou distinguir o **meio que publica** a notícia do **ator que apresenta determinada perspetiva**.

As categorias de ator que pretendo testar incluem: investigadores/universidades, empresas/empregadores, trabalhadores, sindicatos, Governo/reguladores, consultoras, organizações internacionais, jornalista/narrador, outro e não identificável.

Não atribuirei automaticamente ao jornal todas as posições expressas pelos intervenientes citados.

## D. Como pretendo validar a codificação

1. Vou fundamentar as definições na literatura e recolher exemplos positivos, negativos e ambíguos.
2. Aplicarei o manual a um piloto, sem transformar os temas sugeridos pelo levantamento em rótulos humanos.
3. Registarei desacordos e reverei as regras de decisão.
4. Procurarei uma segunda anotação independente de uma subamostra e calcularei a concordância com métricas adequadas, quando viável.
5. Submeterei as alterações aos orientadores e fixarei uma versão estável do manual.
6. Farei a separação de treino, validação e teste por artigo, evitando contaminação por duplicados.

**Esta versão é um instrumento de trabalho; não constitui ainda uma taxonomia validada.**
