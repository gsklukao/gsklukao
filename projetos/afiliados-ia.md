[← Perfil](../README.md) · [IA e automação](../areas/ia-automacao.md)

<h1><img src="../assets/topo-afiliados-ia.svg" width="100%" alt="Afiliados com IA"></h1>

**Encontra produtos, escolhe os que valem a pena, escreve a oferta e distribui nos grupos certos, com a pessoa no controle.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Em produção, em uso próprio | Afiliados e pequenas agências | Node.js, SQLite, WhatsApp, LLM, RAG, MCP |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

Divulgar como afiliado é repetitivo: garimpar produto, conferir comissão e reputação, gerar link, escrever texto e postar em vários grupos sem parecer spam. Feito à mão, não cresce. Feito sem cuidado, o número é bloqueado.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

Um painel web cuida do caminho inteiro, organizado por nicho, com rotinas agendadas e relatórios.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

- **Coleta** produtos por palavra-chave ou loja e elimina repetidos.
- **Qualifica** por comissão mínima e reputação: loja oficial, nota com volume de vendas ou loja forte.
- **Escreve** a chamada de venda com IA, quando essa opção está ligada.
- **Distribui** um produto, vários ou uma campanha inteira, com progresso e cancelamento.
- **Mede** clique, entrega e leitura, com link identificado por grupo.
- **Responde** com apoio de um copiloto, que entende a intenção da mensagem e sugere a resposta.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  C[Coleta]:::n --> Q[Qualificação<br/>comissão e reputação]:::n
  Q --> I[Texto com IA]:::n
  I --> L{Limites<br/>horário e teto}:::v
  L --> E[Grupos]:::n
  E --> M[Cliques, entregas<br/>e leituras]:::n
  M --> R[Relatórios]:::n
  X([Mensagem recebida]):::n --> K[Copiloto<br/>sugere resposta]:::n
  K --> H([Pessoa revisa<br/>e envia]):::v
  B[(Acervo)]:::n -->|só leitura| P[Servidor MCP<br/>para outros agentes]:::v
  classDef n fill:#111b20,stroke:#3a4d58,color:#e8f0f2
  classDef v fill:#12312a,stroke:#3ddc97,color:#e8f0f2
  classDef p fill:#0b1114,stroke:#8299a4,color:#a9bac2,stroke-dasharray:4 4
```

A IA escreve e sugere. O envio segue limites, e a resposta a um cliente passa por uma pessoa.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **O copiloto nunca envia sozinho.** Ele redige, a pessoa revisa e envia.
- **Outros agentes de IA só leem.** O acervo é aberto a eles por um servidor MCP próprio, sem permissão de escrita.
- **O envio respeita limites.** Há janela de horário, intervalo mínimo, teto por grupo e por conta, e pausa após falhas seguidas. O rodízio tira de circulação o canal com problema.
- **Não há dependências de execução.** Usa só o que vem no Node.js, o que reduz manutenção e risco de terceiros.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

- O painel fica em rede privada, sem exposição direta à internet.
- As credenciais ficam fora do código, com um arquivo de exemplo sem valores reais.

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- 166 testes automáticos (1 ignorado) e dez versões marcadas.
- **Não divulgamos** faturamento nem resultado de vendas.
