# Verificação dirigida das exceções da auditoria — 1 de janeiro de 2027

Esta nota complementa a auditoria automática dos 127 candidatos. Não é uma certificação dos 127 textos e **não modifica o catálogo original**.

## Diferenças entre data do catálogo e data do HTML

| ID | Data no catálogo | Data técnica no HTML | Decisão |
|---|---|---|---|
| P009 | 2025-04-04 | 2025-04-03 | Manter por confirmar: a notícia do ECO apresenta 4 de abril de 2025 ao leitor. |
| P025 | 2026-01-27 | 2026-01-26 | Rever a data editorial da RTP; a data técnica não deve substituí-la automaticamente. |
| P027 | 2026-06-04 | 2026-06-02 | Rever a data editorial da RTP; não corrigir apenas com o metadado técnico. |

A P009 foi aberta em pesquisa web; a página mostra expressamente 4 de abril de 2025. Isto ilustra porque o metadado automático não deve ser tratado como verificação humana definitiva.

## Quatro páginas da Renascença com HTTP 403 na auditoria

A auditoria automática devolveu acesso restrito ou bloqueado para **N071, N072, N073 e N074**. Em pesquisa web, foi possível abrir e confirmar a existência das páginas N071, N073 e N074. A N072 continua por confirmar por esta via; a falha de abertura não é prova de inexistência.

**Decisão:** não excluir nenhuma das quatro apenas por HTTP 403.

## Verificações de relevância editorial

- **P025:** a notícia dos Portos de Lisboa e Setúbal contém efetivamente referências à formação de trabalhadores para utilização de IA; poderá ser relevante, embora o assunto principal seja a modernização tecnológica.
- **P027:** a notícia da reforma laboral contém uma referência à utilização de algoritmos e IA no recrutamento e avaliação dos trabalhadores, mas este é um ponto secundário num texto mais amplo. A inclusão dependerá do critério de relevância substantiva aprovado no protocolo.
- **N071:** a notícia inclui utilização de IA e formação por profissionais e estudantes. A delimitação da análise ao trabalho deverá ser revista antes de decidir a inclusão.

## Fontes web utilizadas nesta verificação dirigida

- P009: https://eco.sapo.pt/2025/04/04/tres-em-cada-dez-empregos-portugueses-em-risco-de-colapso-por-causa-da-tecnologia/
- P025: https://www.rtp.pt/noticias/economia/portos-de-lisboa-e-setubal-apostam-750-mil-euros-em-ia-e-infraestrutura-digital_n1713060
- P027: https://www.rtp.pt/noticias/economia/apos-avancos-e-recuos-quais-as-mudancas-que-estao-em-causa-na-lei-laboral_n1744593
- N071: https://rr.pt/noticia/economia/2025/11/20/quase-todos-os-portugueses-ja-usam-ia-mas-maioria-nao-tem-nocao-dos-riscos/448569/
- N073: https://rr.pt/noticia/economia/2024/07/11/ia-ameaca-sobretudo-emprego-das-mulheres-dos-mais-qualificados-e-jovens/385808/
- N074: https://rr.pt/noticia/economia/2024/10/21/estudo-avisa-automacao-e-ia-vao-requalificar-13-milhoes-de-empregos-em-portugal/398372/

A revisão de elegibilidade das restantes notícias e dos direitos de utilização permanece pendente.
