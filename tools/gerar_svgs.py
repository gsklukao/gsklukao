"""Gera as imagens dos casos em assets/. Uso: python tools/gerar_svgs.py

Fonte única dos textos que aparecem em imagem. Mudou o estágio ou a frase de
um projeto? Altere aqui, rode de novo e confira a página correspondente.
"""
from html import escape
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent / "assets"
FUNDO, PAINEL, BORDA = "#0b1114", "#111b20", "#22303a"
VERDE, TEXTO, SUAVE, CINZA, ICONE = "#3ddc97", "#e8f0f2", "#a9bac2", "#8299a4", "#12312a"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,Consolas,'SF Mono',Menlo,monospace"
NO_AR = {"Em produção", "Em uso"}

# arquivo: (sigla, título, linhas da descrição, estágio, tecnologias)
PROJETOS = {
    "gestao-ad": ("AD", "Gestão do AD", ["Do Debian limpo ao domínio pronto,", "com auditoria que denuncia adulteração"], "Versão publicada", "Samba AD · GTK 4 · Python"),
    "soc": ("SOC", "Painel de SOC", ["Alertas de vários clientes viram", "casos com dono, em um lugar só"], "Protótipo em validação", "Next.js · PostgreSQL · Docker"),
    "service-desk": ("SD", "Service desk com agente Windows", ["Chamados, equipamentos e prazos de", "várias empresas, sem misturar os dados"], "Protótipo avançado", "Next.js · PostgreSQL · Go"),
    "afiliados-ia": ("IA", "Afiliados com IA", ["Encontra, qualifica, escreve e distribui", "ofertas, com a pessoa no controle"], "Em produção", "Node.js · RAG · MCP"),
    "operacao-servidor-jogo": ("OP", "Operação de servidor de jogo", ["Um ambiente vivo, com mudanças", "diárias, revisadas e rastreáveis"], "Em produção", "Lua · Python · GitHub Actions"),
    "metodo-pentest": ("PT", "Método de pentest", ["Autorização, escopo fechado", "e prova de cada achado"], "Em uso", "Bash · CodeQL · gitleaks"),
    "agente-whatsapp": ("WA", "Agente de vendas no WhatsApp", ["Conhece o catálogo e sabe", "quando chamar uma pessoa"], "Protótipo funcional", "TypeScript · pgvector · Redis"),
    "loja-entrega-jogo": ("LJ", "Loja com entrega no jogo", ["Pedido que não duplica", "e entrega que não se perde"], "No ar, sem pagamento real", "Next.js · Supabase · Workers"),
    "personagem-persistente": ("NP", "Personagem persistente", ["Continua vivendo no mundo do jogo", "quando o jogador sai"], "Em testes", "Lua · Node.js · Discord"),
}
# arquivo: (título, linhas do cartão, frase do banner)
AREAS = {
    "infraestrutura": ("Infraestrutura", ["Domínio, ativos", "e backup"], ["Servidores, acessos, equipamentos e cópias de segurança que a empresa", "consegue entender, conferir e recuperar."]),
    "seguranca": ("Segurança", ["Pentest e", "diagnóstico"], ["Descobrir o que está exposto, provar, corrigir na ordem certa", "e testar de novo."]),
    "ia-automacao": ("IA e automação", ["Agentes com", "limites claros"], ["Automatizar o repetitivo e deixar com a pessoa", "a decisão que importa."]),
    "web": ("Web e produtos", ["Lojas, sites", "e sistemas"], ["Sites rápidos e sistemas em que cada usuário", "vê só o que é dele."]),
    "jogos": ("Jogos", ["Servidores", "e serviços"], ["Sistemas para servidores em que muita gente joga ao mesmo tempo", "e tudo o que vale algo é decidido no servidor."]),
}


def txt(x, y, s, tam, cor, peso=400, fonte=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{fonte}" font-size="{tam}" font-weight="{peso}" fill="{cor}"{extra}>{escape(s)}</text>'


def svg(nome, larg, alt, titulo, corpo):
    (SAIDA / f"{nome}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{alt}" viewBox="0 0 {larg} {alt}" role="img" aria-label="{escape(titulo, quote=True)}">'
        f"<title>{escape(titulo)}</title>{''.join(corpo)}</svg>\n", encoding="utf-8", newline="\n")


def etiqueta(x, y, s, esc=1.0):
    cor, borda = (VERDE, VERDE) if s in NO_AR else (SUAVE, "#3a4d58")
    larg, alt = round((len(s) * 6.6 + 24) * esc), round(24 * esc)
    return (f'<rect x="{x}" y="{y}" width="{larg}" height="{alt}" rx="{alt / 2}" fill="none" stroke="{borda}"/>'
            + txt(x + larg / 2, y + alt * 0.68, s, 12.5 * esc, cor, extra=' text-anchor="middle"'))


def moldura(nome, alt):
    return [f'<defs><clipPath id="r"><rect width="1000" height="{alt}" rx="16"/></clipPath></defs>',
            f'<g clip-path="url(#r)"><rect width="1000" height="{alt}" fill="{FUNDO}"/><rect width="7" height="{alt}" fill="{VERDE}"/></g>',
            f'<rect x=".5" y=".5" width="999" height="{alt - 1}" rx="15.5" fill="none" stroke="{BORDA}"/>']


def main():
    SAIDA.mkdir(exist_ok=True)
    svg("traco", 24, 16, "", [f'<rect y="6" width="22" height="4" rx="2" fill="{VERDE}"/>'])
    for nome, (sigla, titulo, linhas, estagio, tec) in PROJETOS.items():
        icone = lambda x, y, t: (f'<rect x="{x}" y="{y}" width="{t}" height="{t}" rx="{t * .22:.0f}" fill="{ICONE}"/>'
                                 + txt(x + t / 2, y + t * .63, sigla, round(t * .36), VERDE, 700, MONO, ' text-anchor="middle"'))
        svg(f"card-{nome}", 440, 176, f"{titulo}. {' '.join(linhas)}. {estagio}", [
            f'<rect x=".5" y=".5" width="439" height="175" rx="12" fill="{PAINEL}" stroke="{BORDA}"/>', icone(20, 22, 48),
            txt(84, 40, titulo, 18, TEXTO, 600), txt(84, 66, linhas[0], 14.5, SUAVE), txt(84, 87, linhas[1], 14.5, SUAVE),
            etiqueta(84, 102, estagio), txt(84, 151, tec, 12.5, CINZA, fonte=MONO)])
        svg(f"topo-{nome}", 1000, 210, f"{titulo}. {' '.join(linhas)}. {estagio}", moldura(nome, 210) + [
            icone(48, 48, 84), txt(160, 82, titulo, 36, TEXTO, 700),
            txt(160, 118, " ".join(linhas), 22, SUAVE), etiqueta(160, 144, estagio, 1.25)])
    for nome, (titulo, linhas, frase) in AREAS.items():
        svg(f"area-{nome}", 180, 112, f"{titulo}: {' '.join(linhas)}", [
            '<defs><clipPath id="r"><rect width="180" height="112" rx="10"/></clipPath></defs>',
            f'<g clip-path="url(#r)"><rect width="180" height="112" fill="{PAINEL}"/><rect width="180" height="4" fill="{VERDE}"/></g>',
            f'<rect x=".5" y=".5" width="179" height="111" rx="9.5" fill="none" stroke="{BORDA}"/>',
            txt(16, 39, titulo, 17, TEXTO, 600), txt(16, 67, linhas[0], 14.5, SUAVE), txt(16, 88, linhas[1], 14.5, SUAVE)])
        svg(f"topo-{nome}", 1000, 190, f"{titulo}. {' '.join(frase)}", moldura(nome, 190) + [
            txt(52, 52, "Área", 16, VERDE, 600, MONO), txt(52, 98, titulo, 38, TEXTO, 700),
            txt(52, 134, frase[0], 23, SUAVE), txt(52, 163, frase[1], 23, SUAVE)])
    print(len(list(SAIDA.glob("*.svg"))), "imagens em", SAIDA.name)


if __name__ == "__main__":
    main()
