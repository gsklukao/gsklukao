[← Perfil](../README.md) · [Jogos](../areas/jogos.md)

<h1><img src="../assets/topo-personagem-persistente.svg" width="100%" alt="Personagem persistente"></h1>

**O personagem continua vivendo no mundo do jogo quando o jogador sai, e o dono acompanha e comanda de fora.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Em testes, na bancada | Criadores de conteúdo e servidores de jogo | Lua, Node.js, Next.js, MariaDB, PostgreSQL, Discord |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

O motor do jogo não simula ninguém sem jogador por perto. A ideia de um personagem que vive sozinho 24 horas, do jeito como costuma ser imaginada, não funciona.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

O personagem existe como **estado**: posição, fome, sede, rota e decisões são calculadas no tempo. Quando alguém chega perto, ele aparece no mundo no ponto exato em que deveria estar.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

**No jogo**
- Descansa, explora e coleta enquanto o dono está fora, e escreve um diário do que viveu.
- Pode morrer, virar zumbi e voltar com antídoto, sem perder a história.
- Aparece num radar que abre no celular, seguindo a mesma rota usada no jogo.

**Na central**
- Login pelo Discord, planos e créditos, com pagamento simulado.
- Ordens ao personagem, que o jogo busca e confirma.
- Área de administração.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  D([Dono]):::n --> C[Central<br/>site e Discord]:::n
  C --> O[(Ordens assinadas)]:::v
  K[Servidor do jogo]:::n -->|busca e confirma| O
  K --> E[Estado do personagem<br/>calculado no tempo]:::v
  E -->|jogador por perto| N[Aparece no mundo]:::n
  E -->|ninguém por perto| Z[Continua só<br/>como estado]:::n
  E --> R[Radar no celular]:::n
  classDef n fill:#111b20,stroke:#3a4d58,color:#e8f0f2
  classDef v fill:#12312a,stroke:#3ddc97,color:#e8f0f2
  classDef p fill:#0b1114,stroke:#8299a4,color:#a9bac2,stroke-dasharray:4 4
```

A central guarda as ordens. É sempre o jogo que vem buscar.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **Primeiro, o estudo de viabilidade.** Cada parte da ideia foi avaliada item a item, com o que dá, o que não dá e o porquê. Só depois veio o código.
- **O jogo busca, a central nunca entra.** As ordens são assinadas, e o servidor do jogo não abre nenhuma porta.
- **Créditos em livro de movimentos.** Só recebe linhas novas, nada é reescrito.
- **Aprovação humana** antes de qualquer personagem novo entrar no mundo.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

- Mensagens entre os serviços assinadas e com validade curta, o que impede reaproveitar uma antiga.
- Isolamento por dono no banco da central, com testes.

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- Mais de 30 arquivos de teste na central e sete decisões de arquitetura registradas no jogo.
- **Falta:** validar em servidor aberto a jogadores. Voz, IA de conversa e rotina aprendida estão **planejadas**.
