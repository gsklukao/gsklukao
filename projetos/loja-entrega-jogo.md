[← Perfil](../README.md) · [Web](../areas/web.md)

<h1><img src="../assets/topo-loja-entrega-jogo.svg" width="100%" alt="Loja com entrega no jogo"></h1>

**Feita para o jogador comprar no site e receber no personagem, sem entrega duplicada e sem depender de alguém da equipe.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| No ar, ainda sem pagamento real | Comunidades de jogos que querem loja própria | Next.js, TypeScript, Supabase, Cloudflare Workers e R2 |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

Vender item digital parece simples até a conexão cair no meio. O clique repetido gera dois pedidos, o servidor reinicia e a entrega se perde, ou sai duas vezes.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

Pedido e entrega são tratados como transações. O site registra, a fila garante e o jogo confirma o recebimento.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

- Vitrine de produtos com imagens e vídeos.
- Conta ligada ao Discord e ao personagem do jogador.
- Fila de entregas que o jogo consulta, executa e confirma.
- Reprocessamento de entregas sem confirmação, com registro de tentativas.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  J([Jogador]):::n --> S[Loja]:::n
  S -->|chave única| P[(Pedido)]:::v
  P -.-> G[Pagamento real<br/>planejado]:::p
  G -.-> F[(Fila de entregas)]:::v
  F -->|reserva exclusiva| K[Servidor do jogo]:::n
  K -->|confirma| F
  K --> I[Item no personagem]:::n
  classDef n fill:#0b0d12,stroke:#8a90a0,color:#ffffff
  classDef v fill:#1433e6,stroke:#8c9eff,color:#ffffff
  classDef p fill:#0b0d12,stroke:#b9bec9,color:#dfe4ff,stroke-dasharray:4 4
```

A entrega só termina quando o jogo confirma. Tracejado é o que ainda falta.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **Pedido repetido não duplica.** Cada compra leva uma chave única, e o segundo envio devolve o mesmo pedido.
- **Uma entrega, um responsável.** O banco reserva a entrega, e dois servidores nunca pegam a mesma.
- **Cache sem enfraquecer a proteção.** Um worker na borda acelera as páginas públicas e troca, a cada resposta, o código que autoriza os scripts. Respostas com cookie não entram no cache.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

| Existe hoje | Planejado |
| :--- | :--- |
| O pagamento simulado, usado nos testes, é bloqueado em produção por código e por teste | Pagamento real |
| Registro de eventos de segurança | |
| A esteira barra arquivos de ambiente e cópias de banco | |

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- 23 arquivos de teste, além da verificação que impede subir a produção com pagamento simulado.
- **Falta:** ligar o meio de pagamento real. Até lá, não há venda.
