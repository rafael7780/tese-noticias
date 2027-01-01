# Enquadramentos da inteligência artificial no trabalho em meios noticiosos portugueses

**Dissertação — Mestrado em Business Analytics (ISCTE)**  
**Orientação:** Prof.ª Luísa Domingues e Prof. Ricardo Abreu

## Objetivo da minha investigação

Nesta dissertação, pretendo analisar como meios noticiosos portugueses selecionados enquadram a inteligência artificial (IA) no contexto do trabalho. Procuro distinguir três dimensões principais: **oportunidades, riscos e competências**. Quero também perceber como estes enquadramentos variam entre fontes e ao longo do tempo, sem confundir o discurso noticioso com os níveis efetivos de literacia em IA da população.

**Estado atual:** estou na fase de organização e auditoria de um levantamento exploratório. O catálogo contém **127 notícias candidatas**, ainda não validadas como corpus científico. Não confirmei individualmente a data, a elegibilidade, a disponibilidade do texto integral nem os direitos de utilização de todos os registos.

## O que já tenho implementado

Organizei um primeiro pipeline em Python 3.10+ que:

- Importa as **127 notícias candidatas** do ficheiro CSV, com **9 colunas**;
- Cria uma base de dados **SQLite** com tabelas para artigos, parágrafos e anotações;
- Preserva anotações existentes quando os metadados são novamente importados;
- Identifica datas incompletas, formatos a rever e possíveis coincidências de URL ou título;
- Produz contagens exploratórias por fonte, ano e mês;
- Exporta ficheiros para apoiar a revisão manual;
- Dispõe de testes automáticos executados pelo GitHub Actions.

Nesta fase, o código **não consulta websites**, não recolhe textos integrais, não atribui automaticamente enquadramentos e não determina se a mineração de textos é legalmente permitida.

## Como executo o projeto

Depois de descarregar o repositório, abro um terminal na pasta principal e executo:

```bash
python3 -m pipeline.cli tudo
python3 -m unittest discover -s tests -v
```

Em Windows, posso substituir `python3` por `py`. Nesta fase, não preciso de instalar bibliotecas externas.

Depois da execução, obtenho:

```text
data/processed/corpus_ia_trabalho.sqlite
outputs/auditoria_candidatos.csv
outputs/cobertura_por_ano.csv
outputs/cobertura_por_mes.csv
outputs/grupos_possiveis_duplicados.csv
outputs/resumo_auditoria.json
```

## Organização do repositório

```text
data/raw/              Catálogo original de metadados candidatos
data/processed/        Base SQLite gerada (não publicada)
pipeline/              Código de importação e auditoria
tests/                 Testes do pipeline
docs/                  Protocolo, livro de códigos e decisões científicas
reports/               Síntese da auditoria preliminar
outputs/               Resultados gerados localmente
.github/workflows/     Execução automática dos testes
```

O catálogo `data/raw/catalogo_candidatos_127.csv` contém apenas as colunas desde `ID` até `Temas potenciais (não validados)`, inclusive. Retirei `Grupo de estudo/evento` e todas as colunas seguintes. Vou guardar os estados de revisão e as futuras anotações **separadamente**, sem alterar a lista original de candidatos.

## Como interpreto estes dados

- Trato datas e anos registados como **preliminares**, não como datas confirmadas numa auditoria independente.
- Não considero duas notícias duplicadas apenas por abordarem o mesmo estudo ou acontecimento. Comparo URLs, títulos e, quando autorizado, os próprios textos.
- Não uso a coluna `Temas potenciais (não validados)` como anotação humana nem como verdade de referência para modelos.
- Não considero a ausência de notícias num mês prova de ausência de cobertura jornalística.
- Não divulgo textos integrais protegidos por direitos de autor sem base legal ou autorização adequada.
- Apresentarei conclusões sobre os **meios selecionados e a cobertura disponível**, não sobre toda a imprensa portuguesa.

## Auditoria automática dos 127 links

Para além do pipeline SQLite, implementei um programa separado de consulta aos metadados públicos das páginas:

```bash
python3 scripts/auditar_links.py
```

A execução do programa é acompanhada no workflow [Auditar automaticamente os 127 links](https://github.com/rafael7780/tese-noticias/actions). Guardei o resultado em [data/audits/auditoria_127.csv](data/audits/auditoria_127.csv) e um resumo em [reports/AUDITORIA_127.md](reports/AUDITORIA_127.md).

Na primeira execução, os metadados de **123 URLs** estavam acessíveis e **4 URLs** devolveram bloqueio de acesso automático. Em **64 registos** a data técnica detetada coincidiu com a do catálogo, em **56** foram encontradas datas para análise posterior e em **3** verificaram-se divergências. Estas verificações não equivalem a confirmar a elegibilidade editorial ou os direitos de utilização dos textos. Registei exceções em [reports/EXCECOES_AUDITORIA_127.md](reports/EXCECOES_AUDITORIA_127.md).

## Início da redação

Preparei [o rascunho do Capítulo 1 — Introdução](docs/dissertacao/01_introducao_rascunho.md), em primeira pessoa, para discussão e revisão com os orientadores. Este texto ainda não contém resultados finais e será atualizado após a pesquisa bibliográfica e a definição do corpus.

## Próximos passos que pretendo executar

1. Confirmar URLs, datas, formatos, elegibilidade e condições de utilização dos textos.
2. Rever com os orientadores a seleção das fontes e a cobertura temporal.
3. Definir o manual de codificação por artigo, parágrafo e ator.
4. Anotar uma amostra humana e, quando possível, avaliar a concordância entre anotadores.
5. Comparar um baseline TF-IDF com modelos avançados, incluindo Albertina PT-PT e eventualmente um LLM local, se os dados e recursos o permitirem.
6. Analisar a evolução temporal e desenvolver um dashboard exploratório para o Observatório.

Os critérios preliminares estão em `docs/protocolo_corpus.md` e `docs/livro_codigos_v0.md`; o planeamento está em `docs/plano_etapas.md`.

## Integridade científica e utilização de IA

Durante o desenvolvimento, poderei recorrer a ferramentas de IA para apoiar a programação, a revisão e a organização de documentação. Vou verificar criticamente o código e os resultados e declarar essa utilização conforme as regras do ISCTE. Não apresentarei verificações automáticas como se fossem anotações humanas independentes nem resultados provisórios como conclusões definitivas.

**O repositório contém apenas metadados e código de uma investigação em desenvolvimento. Recomendo mantê-lo privado até esclarecer as condições de partilha.**
