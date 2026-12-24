# Política de segurança

## Por que o código não está aqui

Este repositório **descreve** projetos. O código deles é **privado** porque envolve um destes casos:

- sistemas de **clientes**, cujas informações são confidenciais;
- **infraestrutura em produção**, em que detalhes de ambiente aumentariam a superfície de ataque;
- **achados de segurança** de testes autorizados, que só pertencem ao dono do alvo;
- produtos **ainda não lançados**.

Por isso, nenhum nome de cliente, domínio interno, endereço IP, hostname, credencial ou trecho de código é publicado aqui. Os clientes são descritos pelo setor de atuação.

## O que publicamos e o que não publicamos

| Publicamos | Não publicamos |
| :--- | :--- |
| O problema, a solução e a arquitetura em alto nível | Código-fonte, capturas de tela, configurações e esquemas de banco |
| Os controles de segurança adotados | Achados, provas e relatórios de pentest |
| A stack e o status real do projeto | Nome de clientes, pessoas, domínios e endereços |
| Números agregados, quando verificáveis | Métricas de negócio de clientes |

## Encontrou algo que não deveria estar aqui?

Se achar alguma informação sensível neste repositório, ou uma vulnerabilidade em algum dos nossos projetos públicos:

1. **Não abra uma issue pública.**
2. Use o [relato privado de vulnerabilidade do GitHub](../../security/advisories/new) neste repositório ou o contato em [aiprospera.com.br](https://aiprospera.com.br/).
3. Descreva o que encontrou, onde encontrou e, se for o caso, como reproduzir.

Avisamos quando recebermos e mantemos você informado até a correção.

## Testes autorizados

Testamos sistemas **próprios ou com autorização**, dentro de um **escopo definido por lista**. Não testamos sistemas de terceiros sem contrato ou programa de recompensa que os cubra.
