# Documento SRS - FIAP Marketplace

## 1. Objetivo
Definir os requisitos do FIAP Marketplace, uma plataforma simples para alunos anunciarem, buscarem e negociarem produtos usados dentro do ecossistema academico.

## 2. Escopo
O sistema cobre cadastro de usuarios, publicacao de anuncios, busca de produtos, conversa entre comprador e vendedor e acompanhamento do status de cada negociacao.

## 3. Stakeholders
- Alunos compradores
- Alunos vendedores
- Moderadores
- Administracao academica

## 4. Requisitos funcionais
| ID | Descricao | Prioridade |
| --- | --- | --- |
| RF01 | Permitir cadastro com e-mail institucional. | Alta |
| RF02 | Permitir publicar anuncios com titulo, categoria, preco e descricao. | Alta |
| RF03 | Permitir buscar itens por palavra-chave e categoria. | Alta |
| RF04 | Permitir favoritar anuncios para consulta posterior. | Media |
| RF05 | Permitir iniciar conversa entre comprador e vendedor. | Alta |
| RF06 | Permitir marcar um anuncio como vendido. | Alta |

## 5. Requisitos nao funcionais
| ID | Descricao | Prioridade |
| --- | --- | --- |
| RNF01 | O tempo medio de resposta nas buscas deve ser inferior a 2 segundos. | Alta |
| RNF02 | O sistema deve funcionar em celular e desktop. | Alta |
| RNF03 | Os dados pessoais devem seguir principios basicos de LGPD. | Alta |
| RNF04 | O layout deve manter consistencia visual entre as paginas. | Media |

## 6. Casos de uso resumidos
- UC01: Cadastrar usuario
- UC02: Publicar anuncio
- UC03: Buscar produtos
- UC04: Conversar com vendedor
- UC05: Finalizar venda

## 7. Regras de negocio
- Apenas e-mails institucionais podem criar conta.
- Um anuncio vendido nao pode ser editado para voltar ao catalogo sem moderacao.
- Itens devem informar estado de conservacao e preco.

## 8. Criterios de aceite
- O usuario consegue publicar um anuncio em ate 3 passos.
- A busca retorna produtos filtrados por nome e categoria.
- O vendedor recebe confirmacao ao marcar o item como vendido.
