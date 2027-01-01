# Livro de códigos — proposta v0.1 (NÃO validada)

A validar com a Prof.ª Luísa Domingues e Prof. Ricardo Abreu antes de anotar o conjunto definitivo.

## A. Enquadramento dominante por artigo

Selecionar **um** enquadramento principal quando o texto dá uma ênfase inequívoca:

- **Oportunidade:** IA apresentada sobretudo como facilitadora do trabalho, produtividade, novas tarefas/profissões, inovação ou crescimento de emprego.
- **Risco:** IA apresentada sobretudo como ameaça ao emprego, substituição de tarefas, precariedade, desigualdades ou impactos negativos laborais.
- **Competências:** IA apresentada sobretudo como necessidade de formação, requalificação, aprendizagem ou literacia para uso responsável/profissional.
- **Misto/sem dominante:** equilíbrio real entre dois ou mais frames; necessita exemplos e regras específicas.
- **Indeterminado:** não há informação textual suficiente para decidir, ou a notícia não permite inferência segura.

**Regra experimental:** avaliar título/lead, narrativa principal, citações enfatizadas e conclusão. Não escolher o dominante pela simples presença de palavras nem pela contagem cega dos parágrafos. Registrar excerto curto *apenas quando a utilização é autorizada*; alternativa: indicar posição do parágrafo sem copiar texto.

## B. Presença por parágrafo (multirrótulo)

Para cada parágrafo: `oportunidade`, `risco`, `competencias` = `1` (presente), `0` (ausente) ou `NA` (texto indisponível/ambíguo). Um parágrafo pode ter mais de um `1`. O parágrafo não é observação independente do artigo para divisão treino/teste.

## C. Fonte/ator

**Meio noticioso**: ECO, RTP, etc. É diferente de **ator citado**.

**Ator citado/enunciador** (categorias candidatas): investigadores/universidades; empresas/empregadores; trabalhadores; sindicatos/representantes; Governo/reguladores; consultoras; organizações internacionais; jornalista/narrador; outro; não identificável.

Um artigo pode citar vários atores. Atores devem ser ligados ao parágrafo/alegação quando possível; não atribuir automaticamente ao jornal todas as posições de um entrevistado.

## D. Processo de validação

1. Elaborar definições e exemplos positivos e negativos fundamentados em literatura.
2. Cada anotador codifica uma subamostra **independentemente**, sem consultar pré-rótulos de IA.
3. Identificar confusões, decidir o tratamento de categorias raras, mistos e ambíguos.
4. Medir acordo (Cohen κ por tarefa pertinente, quando houver dois anotadores); relatar também prevalência e acordo bruto.
5. Rever categorias com orientadores; congelar uma versão; reanotar se as definições mudarem substantivamente.
6. Separar amostras de treino/validação/teste **por artigo e por grupo de textos duplicados**.

**Não foram atribuídos aqui novos rótulos a notícias reais.**
