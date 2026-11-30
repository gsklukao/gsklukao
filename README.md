<a href="https://aiprospera.com.br/"><img src="assets/banner.svg" width="100%" alt="Lukas Gabriel, AiProspera: Segurança da Informação, AppSec, DevSecOps e infraestrutura."></a>

<p align="center">
  <a href="https://aiprospera.com.br/contato"><img src="assets/b-whats.svg" width="23%" alt="Solicitar proposta"></a>
  <a href="https://aiprospera.com.br/"><img src="assets/b-site.svg" width="23%" alt="Site"></a>
  <a href="https://linkedin.com/in/lukasgabriel"><img src="assets/b-linkedin.svg" width="23%" alt="LinkedIn"></a>
  <a href="mailto:lukas.gabriel@aiprospera.com.br"><img src="assets/b-email.svg" width="23%" alt="E-mail"></a>
</p>

Profissional de tecnologia com atuação em **segurança de aplicações (AppSec), DevSecOps, infraestrutura e desenvolvimento seguro**. Análise de causa raiz, remediação de vulnerabilidades, automação de controles e operação de ambientes em produção.

Serviços prestados pela [AiProspera](https://aiprospera.com.br/).

<img src="assets/t-habilidades.svg" width="100%" alt="Competências">

| Competência | Escopo |
| :--- | :--- |
| **AppSec** | Revisão de código, autenticação e autorização, validação server-side, CSP e cabeçalhos HTTP |
| **DevSecOps** | Secret scanning, SCA, gates de CI/CD, verificação de proveniência, rollback automatizado |
| **Gestão de vulnerabilidades** | Identificação, triagem por severidade, remediação e validação da correção |
| **Controle de acesso** | Menor privilégio, segregação por função, Row Level Security, gestão de segredos |
| **Resposta a incidentes** | Coleta de evidências, análise de causa raiz (RCA), mitigação e postmortem |
| **Infraestrutura** | Windows Server, Active Directory, Linux, redes, VPS, CDN e DNS |
| **Governança técnica** | Versionamento, gestão de mudanças, registro de decisões (ADR) e runbooks |

<img src="assets/t-faco.svg" width="100%" alt="Serviços">

<p align="center">
  <a href="https://aiprospera.com.br/seguranca"><img src="assets/seguranca.svg" width="49%" alt="Segurança: AppSec, DevSecOps e gestão de segredos"></a>
  <a href="https://aiprospera.com.br/servidores"><img src="assets/servidores.svg" width="49%" alt="Servidores FiveM: arquitetura, deploy e operação"></a>
  <a href="https://aiprospera.com.br/programacao"><img src="assets/programacao.svg" width="49%" alt="Programação: sistemas e integrações sob demanda"></a>
  <a href="https://aiprospera.com.br/sites"><img src="assets/sites.svg" width="49%" alt="Sites: desenvolvimento seguro e testes automatizados"></a>
  <a href="https://aiprospera.com.br/lojas"><img src="assets/lojas.svg" width="49%" alt="Lojas: integração Tebex e entrega automatizada"></a>
  <a href="https://aiprospera.com.br/discord"><img src="assets/discord.svg" width="49%" alt="Discord: integração de logs e auditoria, com parceiro"></a>
</p>

<img src="assets/t-seguranca.svg" width="100%" alt="Casos técnicos: causa raiz e solução">

**Autenticação: chave criptográfica embutida no código** · `CWE-321`
- **Causa raiz:** fallback de segredo JWT estático, que permitia a forja de tokens na ausência da variável de ambiente.
- **Solução:** remoção do fallback, validação de robustez da chave e inicialização *fail-secure*.
- **Validação:** prova de conceito aceita antes da correção e rejeitada com HTTP 401 depois.

**Cadeia de entrega: verificação insuficiente de autenticidade** · `CWE-345`
- **Causa raiz:** controle de origem baseado em metadado de commit, controlável pelo autor.
- **Solução:** proveniência verificada pelo registro do pull request, CI obrigatório e liberação excepcional por SHA completo.
- **Validação:** 23 casos de teste em ambiente simulado, com 4 vetores de bypass bloqueados.

**Gestão de segredos: credenciais em código-fonte** · `CWE-540`
- **Causa raiz:** ausência de controle preventivo no fluxo de versionamento.
- **Solução:** secret scanning no histórico completo, triagem dos achados e verificação contínua no CI com gitleaks.
- **Validação:** 38 repositórios analisados, com teste positivo por segredo sintético.

**Cadeia de suprimentos: componentes vulneráveis** · `CWE-1395`
- **Causa raiz:** framework e dependências desatualizados em aplicação exposta.
- **Solução:** atualização controlada, redução de dependências e auditoria automatizada no CI.
- **Validação:** de 6 pacotes vulneráveis, 1 crítico, para nenhum conhecido, com 81 testes automatizados.

**Aplicação web: política de segurança de conteúdo permissiva** · `CWE-693`
- **Causa raiz:** CSP com `unsafe-eval` e origens externas amplas.
- **Solução:** remoção de `unsafe-eval` em produção, origens restritas e `frame-ancestors 'none'`.
- **Validação:** política verificada por teste automatizado e em produção.

**Disponibilidade: exaustão de memória em servidor de produção**
- **Causa raiz:** capacidade insuficiente, com paginação intensa; rede descartada por evidência.
- **Solução:** mitigação por redução controlada de carga, com registro de decisão e critério de retorno.
- **Validação:** métricas pós-mudança em acompanhamento.

<img src="assets/t-conhecimento.svg" width="100%" alt="Stack técnica">

| Domínio | Tecnologias |
| :--- | :--- |
| **Segurança** | gitleaks, Dependabot, npm audit, GitHub Rulesets, CSP, JWT, RLS |
| **Infraestrutura** | Windows Server, Active Directory, Linux, Cloudflare, Vercel |
| **Desenvolvimento** | TypeScript, React, Next.js, Node.js, Python, Lua |
| **Dados** | PostgreSQL, Supabase, MySQL |
| **Automação e CI/CD** | GitHub Actions, PowerShell, n8n |
| **Plataforma de jogos** | FiveM, Qbox, MRI, ox_lib |

<img src="assets/t-trabalhos.svg" width="100%" alt="Projetos">

| Projeto | Escopo técnico | Acesso |
| :--- | :--- | :--- |
| **[AiProspera](https://aiprospera.com.br/)** | Aplicação Next.js com CI, testes automatizados e política de segurança de conteúdo | Público |
| **[TECNO Ti](https://tecnoti.aiprospera.com.br/)** | Site institucional para empresa de TI e segurança da informação | Público |
| **Pipeline de entrega FiveM** | Pull request, CI, verificação de proveniência, deploy por agente e rollback automatizado | Privado |
| **Loja e API** | Next.js e Supabase, com bloqueio de pagamento simulado em produção | Privado |
| **Sistema de voz para NPC** | Áudio 3D, sincronização e legendas em Lua | Privado |

<sub>Desenvolvimento assistido por IA, com definição de requisitos, aprovação das mudanças e operação sob minha responsabilidade.</sub>

<img src="assets/t-contato.svg" width="100%" alt="Contato">

**Serviços:** [aiprospera.com.br/contato](https://aiprospera.com.br/contato) · **Profissional:** [LinkedIn](https://linkedin.com/in/lukasgabriel) · **E-mail:** lukas.gabriel@aiprospera.com.br

<details>
<summary>English</summary>

Technology professional working in **application security, DevSecOps, infrastructure and secure development**: root cause analysis, vulnerability remediation, control automation and production operations. Services provided through AiProspera.

</details>
