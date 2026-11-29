# Lukas Gabriel

**Full-stack developer and automation engineer with an infrastructure background.**
I build web products and FiveM game servers, and the process that ships and protects them.

[Website](https://aiprospera.com.br/) · [LinkedIn](https://linkedin.com/in/lukasgabriel)

## Featured: safe deploys for a live FiveM server
**Problem.** Changes reached a small production VPS by hand, with no clear history or way back.

**What I built.** A path from branch to production that can be checked and undone:

```mermaid
flowchart TD
  A["Branch and local secret check"] --> B["Pull request"]
  B --> C["CI and gitleaks"]
  C -->|green| D["Merge by a validator"]
  D --> E["Server agent checks origin and CI"]
  E --> F["Apply and check health"]
  F -->|healthy| G["Keep"]
  F -->|failed| H["Roll back and alert"]
```

**What I learned.** The first origin check trusted commit titles, which anyone can write. I replaced it with the pull request record and tests for the attacks that used to pass. A full case study is being prepared.

## Recent work
| Project | What I did | Stack |
| --- | --- | --- |
| [aiprospera.com.br](https://aiprospera.com.br/) | Rebuilt as a services site: 81 automated tests, CI, security headers and known npm vulnerabilities brought from 6 to 0 | Next.js, TypeScript, Vercel |
| Security review of my repositories and one team repository | Scanned the full Git history of 37 of my repositories and one team repository with gitleaks, classified the findings and enabled protections in mine | gitleaks, GitHub API |
| Web store and API (private) | CI with lint, types and tests, and a guard that stops simulated payments in production | Next.js, Supabase |
| NPC voice system (private) | Pre-generated speech, 3D audio and captions inside a live FiveM server | Lua, FiveM |
| Personal finance app (private) | Multi-user, with access enforced by Row Level Security | Next.js, Postgres |

Public: [Lineage2](https://github.com/gsklukao/Lineage2), a launch landing page with a countdown.

## How I work
1. Read and measure before touching.
2. One subject per change, with a reason, a test and a way back.
3. Secrets stay out of Git. If one leaks, it gets revoked, because deleting it is not enough.
4. Least privilege for people, services and tokens.
5. Write down incidents, decisions and limits.

## Stack
**Web:** TypeScript, React, Next.js, Node.js, Supabase/PostgreSQL, MySQL

**Security and delivery:** gitleaks, Dependabot, GitHub Actions, branch rules, CSP

**Automation and infrastructure:** PowerShell, Python, n8n, Windows Server, Active Directory, Linux, Cloudflare, Vercel

**Game:** FiveM, Lua, Qbox, MRI, ox_lib

I work with AI assistance: I set the requirements, approve my changes before they ship and operate the result.

---

## Em português
Desenvolvedor full-stack e de automação, com base em infraestrutura. Construo produtos web e servidores de jogo FiveM, e o processo que os coloca no ar com segurança: pull request, CI, gitleaks, publicação com verificação e volta. Trabalho com auxílio de IA: defino os requisitos, aprovo minhas mudanças antes de subirem e opero o resultado.
