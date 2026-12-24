[← Perfil](../README.md) · [Infraestrutura](../areas/infraestrutura.md)

<h1><img src="../assets/topo-gestao-ad.svg" width="100%" alt="Gestão do AD"></h1>

**Administra usuários, pastas e acessos de uma empresa em Samba AD, com uma janela simples e uma trilha de auditoria que denuncia adulteração.**

| Estágio | Para quem | Tecnologias |
| :--- | :--- | :--- |
| Versão publicada (2.1.0), validada em servidor de testes | Empresas que querem domínio sem licença de Windows Server, e prestadoras de TI que cuidam de várias | Bash, Python, GTK 4, libadwaita, Samba AD, Debian |

## <img src="../assets/traco.svg" width="24" alt=""> O problema

Toda empresa deveria saber responder a três perguntas: quem acessa o quê, quem autorizou e o que mudou. Sem um padrão, as permissões crescem sem controle, quem saiu continua com acesso e ninguém consegue provar o que foi feito.

## <img src="../assets/traco.svg" width="24" alt=""> A solução

Um instalador transforma um Debian limpo em controlador de domínio. Depois disso, a equipe de TI trabalha em uma janela: admite, muda acessos, desliga e confere. O setor da pessoa define as pastas. A política define as regras, como o uso de pen drive. São duas decisões separadas, e uma não interfere na outra.

## <img src="../assets/traco.svg" width="24" alt=""> O que já faz

**Servidor**
- Provisiona o domínio a partir de uma ficha validada: rede, DNS, zona reversa, firewall e conta de administração. Para no primeiro erro.
- Confere a saúde do servidor e diz o que fazer em cada item que falhar.

**Pessoas e acessos**
- Cria a conta no padrão `nome.sobrenome`, com pasta pessoal, cota e unidades de rede já mapeadas.
- Define o acesso por setor em três níveis: sem acesso, leitura ou escrita.
- Abre uma ficha por pessoa, setor ou equipe para gerir quem é membro de quê. As mudanças ficam pendentes, com um resumo, até alguém salvar.
- Agrupa permissões em equipes. Tirar a pessoa da equipe tira o que vinha dela.
- Mostra em português quem pode o quê em cada pasta, traduzindo a permissão técnica do Windows.

**Prestador de serviço**
- A conta do técnico externo fica desligada e é liberada por 4, 12 ou 24 horas.
- Quando o prazo acaba, o domínio recusa a senha. Uma rotina desliga a conta, retira a permissão e troca a senha.

**Desligamento**
1. Troca a senha e desabilita a conta.
2. Move as pastas para uma área fora da rede e confere cada arquivo por SHA-256.
3. Remove a pessoa de todos os grupos, um a um, com registro.
4. Leva a conta para a área de desativados.

Se a conferência dos arquivos falhar, o processo para e avisa que ficou incompleto. Quem voltar à empresa pode ser readmitido, com ou sem os arquivos antigos.

## <img src="../assets/traco.svg" width="24" alt=""> Por dentro

```mermaid
flowchart TB
  T([Equipe de TI]):::n --> J[Janela<br/>sem privilégio]:::n
  J -->|senha de administrador| S[Sessão<br/>expira sozinha]:::n
  S --> M[Motor<br/>valida e executa]:::v
  M --> AD[(Samba AD<br/>contas e grupos)]:::n
  M --> P[(Pastas<br/>permissões e cotas)]:::n
  M --> A[Trilha encadeada<br/>por hash]:::v
  P -->|eventos de arquivo| D[Registro do dia<br/>fechado e imutável]:::n
  D -->|hash| A
  classDef n fill:#0b0d12,stroke:#8a90a0,color:#ffffff
  classDef v fill:#1433e6,stroke:#8c9eff,color:#ffffff
  classDef p fill:#0b0d12,stroke:#b9bec9,color:#dfe4ff,stroke-dasharray:4 4
```

A janela nunca toca no domínio. Tudo passa pelo motor, que valida de novo e registra.

## <img src="../assets/traco.svg" width="24" alt=""> Decisões de engenharia

- **A auditoria se protege.** Cada linha da trilha carrega o hash da anterior. O registro de arquivos de cada dia é fechado, marcado como imutável e tem o hash anotado na trilha. Há carimbo de tempo externo (RFC 3161) opcional, e só o hash sai do servidor.
- **A janela não tem privilégio.** Ela roda como usuário comum e fala com uma sessão de administrador, que aceita apenas os comandos do motor e expira por inatividade.
- **A configuração recusa o perigoso.** Nenhuma ação pode deixar o domínio sem administrador ativo.
- **O disco é conferido antes.** Se o volume de dados estiver desmontado, nada é executado.

## <img src="../assets/traco.svg" width="24" alt=""> Segurança

| Existe hoje | Como funciona |
| :--- | :--- |
| Senhas protegidas | Vão pela entrada padrão: não aparecem na tela, na lista de processos nem nos registros |
| Servidor endurecido | Sem acesso anônimo ou de convidado, com registro de cada autenticação |
| Uma operação por vez | Uma trava impede que duas alterações se cruzem |
| Mudança de configuração rastreada | A trilha guarda o valor antigo e o novo |

O bloqueio de pen drive depende de uma política criada no Windows. A ferramenta organiza as contas para que ela seja aplicada.

## <img src="../assets/traco.svg" width="24" alt=""> Estágio e evidência

- Versão 2.1.0, de dezembro de 2026, com o mesmo código da versão de teste validada no servidor de testes.
- 132 testes automáticos (71 do motor e 61 da janela e das regras), em um Debian 13, além de análise estática e busca por segredos.
- Documentação de governança, implantação, permissões e segurança, além de um gerador de vídeos tutoriais com dados fictícios.
- **Falta:** o relatório mensal de revisão de acessos, o envio da trilha para um servidor de registros externo e o painel de indicadores. A validação foi em servidor de testes, não no dia a dia de uma empresa.

> **Precisa disso no dia a dia da sua empresa?** A gestão de TI, com chamados, equipamentos, acessos e rede, é com a [TECNO Ti](https://tecnoti.com/).
