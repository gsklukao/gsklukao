[← Perfil](../README.md) · [IA e automação](../areas/ia-automacao.md)

<h1><img src="../assets/topo-agente-whatsapp.svg" width="100%" alt="Agente de vendas no WhatsApp"></h1>

**Um atendente com IA que conhece o catálogo da empresa, responde a qualquer hora e sabe quando chamar uma pessoa.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Protótipo funcional | Pequenas empresas que vendem pelo WhatsApp | TypeScript, Next.js, PostgreSQL, pgvector, Redis, Docker |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

O cliente pergunta às 22h e compra de quem responde primeiro. Um robô de menu não resolve, e uma IA solta inventa preço.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

Cada empresa tem número, catálogo, base de conhecimento e personalidade próprios. O agente conduz a conversa por etapas, consulta o que a empresa cadastrou e passa para uma pessoa quando precisa, já com um resumo.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

- **Conversa com etapas definidas,** com regras de entrada e validação antes de responder.
- **Busca por significado** na base de conhecimento e no catálogo.
- **Memória** de perfil, sessão e respostas aprendidas.
- **Passagem para uma pessoa** com resumo da conversa.
- **Painel de gestão** com contatos, conversas, indicadores e configuração da IA em sete áreas.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  C([Cliente]):::n --> W[WhatsApp]:::n --> F[Fila da empresa]:::n
  F --> O[Orquestrador<br/>por etapas]:::v
  B[(Catálogo, base<br/>e memória)]:::n --> O
  O --> M1[Modelo principal]:::n
  M1 -.->|falhou| M2[Segundo modelo]:::n
  M2 -.->|falhou| M3[Modelo local]:::n
  O --> V[Validação<br/>da resposta]:::v --> W
  O -->|quando precisa| H([Pessoa<br/>recebe o resumo]):::n
  classDef n fill:#0b0d12,stroke:#8a90a0,color:#ffffff
  classDef v fill:#1433e6,stroke:#8c9eff,color:#ffffff
  classDef p fill:#0b0d12,stroke:#b9bec9,color:#dfe4ff,stroke-dasharray:4 4
```

Se o modelo principal falha, o próximo assume. Se a conversa pede, uma pessoa entra.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **Três níveis de modelo de IA.** Se o principal falha, entra o segundo. O último roda localmente.
- **Busca sem custo por consulta.** A representação dos textos é calculada no próprio servidor.
- **Uma fila por empresa.** O pico de uma não atrasa as outras.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

- Cada empresa tem um segredo próprio para receber mensagens.
- Dados e conversas separados por empresa.
- Limite de mensagens por número e descarte de repetidas.

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- 22 arquivos de teste no agente.
- **Falta:** integração contínua no agente e validação com uma empresa em operação real.
