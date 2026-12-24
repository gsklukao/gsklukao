[← Perfil](../README.md) · [Infraestrutura](../areas/infraestrutura.md)

<h1><img src="../assets/topo-service-desk.svg" width="100%" alt="Service desk com agente Windows"></h1>

**Uma plataforma para a prestadora de TI atender várias empresas: chamados, equipamentos, prazos e auditoria, sem misturar os dados de ninguém.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Protótipo avançado (alfa) | Prestadoras de TI com vários clientes | Next.js, TypeScript, Prisma, PostgreSQL, Go |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

Quem atende muitas empresas perde tempo com o básico: qual máquina é essa, de quem é, o que já aconteceu com ela. O chamado fica num lugar, o inventário em outro e o histórico na memória do técnico.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

Tudo segue uma linha só: empresa, funcionário, computador, chamado, técnico, diagnóstico, solução e histórico. O chamado já nasce ligado ao equipamento, e o equipamento carrega a própria história.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

- **Chamados:** numeração sem repetição, triagem, prioridade, comentários internos e externos, diagnóstico, solução e histórico.
- **Ativos:** ficha com hardware, software e patrimônio, além de movimentações e manutenções.
- **Rede:** análise de conectividade registrada dentro do chamado.
- **Prazos:** SLA em horas úteis, por prioridade, empresa ou categoria.
- **Gestão:** tempo de resposta e de solução por técnico, painel e relatórios calculados no banco.
- **Acompanhamento:** quem abriu o chamado consulta o andamento por um link, sem criar conta.

### O agente Windows

É um programa em Go, feito só com a biblioteca padrão, que permite abrir chamado direto da máquina:

- vincula o computador à empresa por um código;
- guarda a credencial selada pelo próprio Windows (DPAPI);
- abre o formulário apenas na própria máquina;
- sem internet, guarda o chamado numa fila e envia depois.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  U([Usuário]):::n --> G[Agente Windows<br/>fila sem internet]:::v
  G -->|credencial da máquina| API[API de chamados]:::n
  T([Técnico]):::n --> W[Painel web]:::n
  W --> R[Permissão e empresa<br/>conferidas no servidor]:::v
  API --> R
  R --> B[(PostgreSQL)]:::n
  R --> L[Trilha de auditoria]:::n
  U -.->|link com código| C[Acompanhamento<br/>sem conta]:::n
  classDef n fill:#0b0d12,stroke:#8a90a0,color:#ffffff
  classDef v fill:#1433e6,stroke:#8c9eff,color:#ffffff
  classDef p fill:#0b0d12,stroke:#b9bec9,color:#dfe4ff,stroke-dasharray:4 4
```

O agente fala com a mesma plataforma que a equipe usa, mas com credencial própria.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **A máquina tem credencial própria,** separada da pessoa. Dá para revogar um computador sem mexer em nenhum usuário, e o efeito vale na requisição seguinte.
- **O isolamento entre empresas é testado.** Há testes de integração para isso, e não só uma regra escrita.
- **As decisões estão registradas** em documentos próprios, com motivo e alternativas.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

| Existe hoje | Planejado |
| :--- | :--- |
| 5 perfis e 21 permissões, validados no servidor | Serviço nativo do Windows |
| Credenciais de máquina guardadas como HMAC, nunca em texto | Assinatura digital do agente |
| Trilha de operações sensíveis | Inventário automático |

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- A integração contínua confere dependências, migrações em banco limpo, tipos, testes e build, tanto da plataforma quanto do agente.
- O desenho parte de uma operação com mais de 15 empresas e 600 equipamentos. **Isso é meta de projeto, não uso atual.**
- **Falta:** cumprir os critérios de qualidade para a primeira versão estável.

> **Precisa disso no dia a dia da sua empresa?** A gestão de TI, com chamados, equipamentos, acessos e rede, é com a [TECNO Ti](https://tecnoti.com/).
