# Portfolio - Engenharia de Software | FIAP 2026

## Sobre este repositorio
Este repositorio reune os exercicios desenvolvidos ao longo das aulas de Engenharia de Software. A proposta foi organizar os artefatos por aula, deixando visiveis o raciocinio de modelagem, as implementacoes em Python e os prints de execucao utilizados como evidencia.

## Como executar os exercicios
Todos os exercicios com codigo podem ser executados individualmente via terminal, a partir da raiz do projeto.

```bash
py -3 aula-03-requisitos/gymtrack_validador.py
py -3 aula-04-srs/srs_marketplace.py
py -3 aula-05-casos-de-uso/biblioteca_digital.py
py -3 aula-06-atividades/cadastro_usuario.py
py -3 aula-07-sequencia/transferencia_nubank.py
py -3 aula-08-classes/streaming_netflix.py
```

## Pre-requisitos
- Python 3.10 ou superior
- Terminal com suporte ao comando `py -3`

## Instalacao
1. Clone o repositorio.
2. Entre na pasta do projeto.
3. Execute o arquivo da aula desejada com `py -3`.

## Exercicios por Aula

### Aula 03 - Requisitos Funcionais vs. Nao-Funcionais

#### Codigo
Arquivo principal: [`aula-03-requisitos/gymtrack_validador.py`](aula-03-requisitos/gymtrack_validador.py)

O script simula um caso do app GymTrack e valida regras funcionais e nao funcionais relacionadas a um treino. A atividade destaca como requisitos podem ser traduzidos para regras objetivas de negocio e verificacao.

#### Execucao
![Saida do GymTrack](aula-03-requisitos/aula03-output.png)

O print mostra a sessao de treino avaliada no terminal e a lista de requisitos aprovados. Isso evidencia tanto o comportamento esperado do sistema quanto a checagem das restricoes definidas.

### Aula 04 - Documento SRS

#### Codigo
Arquivo principal: [`aula-04-srs/srs_marketplace.py`](aula-04-srs/srs_marketplace.py)

Documento complementar: [`aula-04-srs/documento-srs.md`](aula-04-srs/documento-srs.md)

Nesta aula foi consolidado um resumo estruturado do SRS do FIAP Marketplace, com requisitos classificados por tipo e prioridade. O codigo funciona como uma validacao simples do catalogo de requisitos, enquanto o markdown registra o documento textual.

#### Execucao
![Saida do SRS](aula-04-srs/aula04-output.png)

O output destaca a contagem de requisitos, os casos de uso e o checklist de qualidade do documento. Assim, a execucao reforca a organizacao do artefato produzido.

### Aula 05 - UML e Casos de Uso

#### Diagrama
![Diagrama de casos de uso](aula-05-casos-de-uso/diagrama-casos-de-uso.png)

O diagrama apresenta os principais atores da Biblioteca Digital e as interacoes centrais do sistema, como consultar catalogo, emprestar e devolver livros. A modelagem foi simplificada para enfatizar o fluxo principal do dominio.

#### Codigo
Arquivo principal: [`aula-05-casos-de-uso/biblioteca_digital.py`](aula-05-casos-de-uso/biblioteca_digital.py)

O codigo implementa um catalogo basico, cadastro de usuarios e regras de emprestimo e devolucao. A atividade conecta a visao do caso de uso com uma implementacao orientada a objetos enxuta.

#### Execucao
![Saida da Biblioteca Digital](aula-05-casos-de-uso/aula05-output.png)

O print registra o cadastro inicial, a realizacao dos emprestimos e a devolucao de um livro. Isso ajuda a comprovar o funcionamento das regras modeladas na aula.

### Aula 06 - Diagramas de Atividades

#### Diagrama
![Diagrama de atividades](aula-06-atividades/diagrama-atividades.png)

O fluxo descreve a jornada de cadastro com swimlanes separando usuario, sistema e administrador. A imagem evidencia os pontos de validacao automatica e a decisao final de aprovacao ou reprovacao.

#### Codigo
Arquivo principal: [`aula-06-atividades/cadastro_usuario.py`](aula-06-atividades/cadastro_usuario.py)

O script transforma o fluxo em uma pequena automacao de cadastro, com validacoes de e-mail, CPF e senha. O resultado final mostra como o processo de negocio pode ser representado tanto visualmente quanto em codigo.

#### Execucao
![Saida do cadastro](aula-06-atividades/aula06-output.png)

O terminal mostra um exemplo aprovado e outro reprovado, destacando as diferencas de caminho no processo. Esse contraste ajuda a visualizar as decisoes previstas no diagrama.

### Aula 07 - Diagramas de Sequencia

#### Diagrama
![Diagrama de sequencia](aula-07-sequencia/diagrama-sequencia.png)

O diagrama representa a troca de mensagens entre cliente, app, servico antifraude e contas bancarias durante uma transferencia. A sequencia deixa claro onde ocorrem validacao, debito, credito e notificacao.

#### Codigo
Arquivo principal: [`aula-07-sequencia/transferencia_nubank.py`](aula-07-sequencia/transferencia_nubank.py)

O codigo replica o fluxo da transferencia e separa responsabilidades por objetos simples. Essa abordagem torna mais facil enxergar a correspondencia entre mensagens do diagrama e chamadas do programa.

#### Execucao
![Saida da transferencia](aula-07-sequencia/aula07-output.png)

O print mostra uma transferencia aprovada e uma bloqueada pelo limite de seguranca. Com isso, o comportamento do fluxo principal e de excecao fica documentado.

### Aula 08 - Diagramas de Classes

#### Diagrama
![Diagrama de classes](aula-08-classes/diagrama-classes.png)

O modelo de classes apresenta as entidades centrais de um sistema de streaming, incluindo midias, catalogo, usuario, plano e player. A heranca entre `Midia`, `Filme` e `Serie` reforca a reutilizacao de atributos comuns.

#### Codigo
Arquivo principal: [`aula-08-classes/streaming_netflix.py`](aula-08-classes/streaming_netflix.py)

O script implementa a estrutura orientada a objetos desenhada no diagrama e demonstra busca por genero, reproducao e favoritos. Assim, o exercicio conecta modelagem estatisca e comportamento observavel.

#### Execucao
![Saida do streaming](aula-08-classes/aula08-output.png)

O output mostra a listagem de sugestoes, o inicio da reproducao e a formacao da lista de favoritos. Isso confirma a integracao entre catalogo, player e perfil do usuario.

### Aula 09 - Arquitetura MVC

#### Arquitetura MVC
![Arquitetura MVC](aula-09-arquitetura/todo_mvc.png)

O esquema MVC organiza a To-Do List em camadas de modelo, controle e interface, deixando clara a separacao de responsabilidades. Essa divisao facilita manutencao, testes e evolucao do sistema.

#### Prototipo
![Prototipo de telas](aula-09-arquitetura/telas-figma.png)

As telas simulam um prototipo navegavel com lista de tarefas, filtros e formulario de cadastro de atividade. A ideia foi representar visualmente como a arquitetura pode se refletir na experiencia do usuario.

## Links
- Repositorio publico: [dudu-initial/cp3-engsoft](https://github.com/dudu-initial/cp3-engsoft)
