[← Perfil](../README.md) · [Segurança](../areas/seguranca.md)

<h1><img src="../assets/topo-soc.svg" width="100%" alt="Painel de SOC"></h1>

**Um painel único para a prestadora de TI acompanhar a segurança de todos os clientes e transformar alertas em casos com dono.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Protótipo em validação com a equipe (0.1.0) | Prestadoras de TI que cuidam da segurança de várias empresas | Next.js, React, TypeScript, Node.js, PostgreSQL, Docker |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

O antivírus avisa, mas não conta a história. Um alerta fica no console de segurança, a queda do servidor fica no monitoramento, e ninguém liga uma coisa à outra. Com muitos clientes, o que é urgente some no meio do que já foi resolvido.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

O painel lê o console de antivírus de todos os clientes, cruza com o monitoramento da rede e junta os eventos relacionados em um caso só. Cada caso explica em português o que foi encontrado e tem um responsável.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

- **Visão geral:** mapa dos clientes, ameaças ao vivo, nota de segurança e o que pede ação. Cada pessoa escolhe os blocos e a ordem.
- **Máquinas e servidores:** o parque inteiro, com destaque para sistemas sem suporte, máquinas sem antivírus e servidores que pararam de responder.
- **Ameaças e casos:** correlação de eventos, quarentena e responsável por caso.
- **Regras por cliente:** cada empresa tem a própria política.
- **Licenças e relatórios:** o que pode ser liberado e um PDF por cliente.
- **Acesso:** três perfis, e um usuário pode ficar preso a um único cliente.

### Como um alerta vira caso

| O que acontece | O que o painel faz |
| :--- | :--- |
| Ameaça e queda na mesma máquina em até 60 minutos | Abre um caso crítico |
| A mesma ameaça em 3 ou mais máquinas do cliente em até 60 minutos | Trata como surto, em um caso só |
| Evento novo em máquina que já tem caso aberto e relacionado | Entra no caso, sem criar outro |
| Ameaça comum que o antivírus já bloqueou | Fica no histórico, sem ocupar a fila |

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  AV[Console de antivírus]:::n -->|só consulta| C[Coletor<br/>guarda a chave]:::v
  C --> B[(PostgreSQL)]:::n
  M[Monitoramento<br/>da rede]:::n -->|API com token| W[Painel<br/>sessão e permissão]:::v
  B <--> W
  E([Equipe]):::n --> L[Login externo<br/>e túnel]:::n
  L --> W
  W --> A[Auditoria<br/>que não se apaga]:::v
  classDef n fill:#111b20,stroke:#3a4d58,color:#e8f0f2
  classDef v fill:#12312a,stroke:#3ddc97,color:#e8f0f2
  classDef p fill:#0b1114,stroke:#8299a4,color:#a9bac2,stroke-dasharray:4 4
```

A chave do antivírus só chega ao coletor. O painel não a conhece.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **A coleta só consulta.** O coletor tem uma lista fechada de consultas e recusa qualquer outra. O único comando que muda algo no antivírus liga ou desliga o aviso na hora, fica à parte, roda à mão e pede confirmação.
- **Bloqueado não é urgente.** O que o antivírus resolveu sozinho vai para o histórico, a não ser que seja crítico ou parte de um surto.
- **Queda sozinha não é ataque.** A queda que vem do monitoramento fica guardada para cruzar com o que vier depois.
- **Real e fictício não se misturam.** A demonstração usa um banco e os dados reais usam outro.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

| Existe hoje | Ainda falta |
| :--- | :--- |
| Sessão e permissão conferidas nas telas e nas ações, e token nas integrações | Verificação em duas etapas no próprio painel |
| Auditoria que o banco não deixa alterar nem apagar | Trocar e recuperar a senha pela tela |
| Senha com scrypt, bloqueio após 5 erros e sessão de 8 horas | Bloqueio da branch principal no GitHub, hoje feito na máquina de quem desenvolve |
| Contêineres sem privilégio e banco sem rede externa | |
| Acesso externo atrás de um login próprio, sem porta aberta | |

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- Primeira versão (0.1.0), de dezembro de 2026, em validação com a equipe.
- 56 testes automáticos. A cada mudança, a esteira também confere tipos, build e dependências, sobe tudo em Docker com dados fictícios e procura segredos e falhas no código.
- **Falta:** concluir a validação e automatizar a instalação no servidor, que ainda é manual.
