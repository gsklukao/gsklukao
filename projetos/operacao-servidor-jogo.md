[← Perfil](../README.md) · [Jogos](../areas/jogos.md)

<h1><img src="../assets/topo-operacao-servidor-jogo.svg" width="100%" alt="Operação de servidor de jogo"></h1>

**Um ambiente vivo, com jogadores conectados e mudanças todos os dias, operado com a disciplina de um sistema de empresa.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Em produção | Comunidades de jogos e equipes que operam um sistema que não pode parar | Lua, TypeScript, Python, PowerShell, MariaDB, GitHub Actions |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

Servidor de jogo costuma ser mantido com arquivo editado direto na máquina. Funciona até o dia em que algo quebra e ninguém sabe o que mudou, quem mudou nem como voltar.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

O servidor inteiro virou um repositório com regras. Toda mudança passa por branch, verificação automática e revisão. Um agente próprio aplica no servidor o que foi aprovado e registra a versão instalada.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

**Entrega**
- Aplica na hora os módulos que permitem isso e deixa os demais para a janela de manutenção.
- Guarda no histórico também o que a equipe ajusta pelos painéis do jogo.
- Publica as versões com notas em linguagem simples, para jogadores e equipe.

**Volta atrás**
- Confere se o jogo respondeu depois de cada atualização. Se falhar, desfaz sozinho e avisa a equipe.

**Controle**
- Barra segredos e erros de sintaxe antes da aprovação.
- Mantém um catálogo dos módulos e de como eles se ligam.
- Compara o que está no repositório com o que está no servidor.

**Jogo**
- Mais de cem módulos na categoria própria do servidor, entre sobrevivência, clãs, economia, montaria, parkour e ferramentas da equipe.
- Na leva mais recente: fábrica de veículos, operações por região e contratos entre clãs. **Passaram nos testes automáticos, e a validação dentro do jogo ainda não terminou.**

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  D([Equipe]):::n --> B[Branch]:::n --> V[Verificação<br/>segredos e sintaxe]:::v
  V --> R[Revisão]:::n --> A[Agente de entrega]:::v
  A --> Q{Pode aplicar<br/>agora?}:::n
  Q -->|sim| S[(Servidor ao vivo)]:::n
  Q -->|não| J[Janela de<br/>manutenção]:::n --> S
  S -->|ajustes feitos no jogo| H[Histórico]:::n
  A -->|versão instalada| H
  classDef n fill:#0b0d12,stroke:#8a90a0,color:#ffffff
  classDef v fill:#1433e6,stroke:#8c9eff,color:#ffffff
  classDef p fill:#0b0d12,stroke:#b9bec9,color:#dfe4ff,stroke-dasharray:4 4
```

Nada chega ao servidor sem passar pela verificação, e o que muda dentro do jogo volta para o histórico.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **O servidor manda.** O cliente do jogador pede, o servidor decide. É o que sustenta economia e combate.
- **Regra nova nasce em observação.** Um sistema que pune primeiro avisa o que faria, e só é ligado depois de revisado.
- **Arquivo pesado fica fora do Git,** mas com inventário e hash, para garantir que nada se perca.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

- Verificação de segredos na máquina de quem desenvolve e na esteira.
- Testes de segurança autorizados, com relatório separado e acesso restrito.

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- Mais de 1.600 commits de uma equipe, em versões numeradas.
- O servidor usa também uma base pública e recursos de terceiros. **Não apresentamos esse código como nosso.**
