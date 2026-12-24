"""Gera todas as imagens de assets/. Uso: python tools/gerar_svgs.py (precisa de fonttools).

Fonte única dos textos que aparecem em imagem. Mudou o estágio ou a frase de
um projeto? Altere aqui, rode de novo e confira a página correspondente.
As cores e as regras da marca estão no manual do site (marca/README.md).
"""
import math
import random
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

RAIZ = Path(__file__).resolve().parent
SAIDA = RAIZ.parent / "assets"
AZUL, TINTA, BRANCO = "#1433e6", "#0b0d12", "#ffffff"
CEU, SUAVE, BORDA = "#8c9eff", "#b9bec9", "#3a4050"  # apoio sobre tinta
NEVOA = "#dfe4ff"  # apoio sobre azul
CLAROS = ["#5f78ff", "#768bff", "#8c9eff", "#a3b1ff", "#bac5ff", "#d1d8ff", "#e8ecff", "#ffffff"]
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Noto Sans',Helvetica,Arial,sans-serif"
NO_AR = {"Em produção", "Em uso"}
CONTRIBUICOES = 3089  # um ponto do banner para cada uma, em 24/12/2026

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
# arquivo: (título, linhas, ícone)
SERVICOS = {
    "soc": ('SOC', ['Monitoramento, correlação', 'e tratamento de casos'],
        '<path d="M3 12h4l3-7 4 14 3-7h4"/>'),
    "appsec": ('AppSec e DevSecOps', ['Aplicação e esteira', 'seguras, do código ao deploy'],
        '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.500-1-8-4-8-9V6zM9 12l2 2 4-4"/>'),
    "infraestrutura": ('Infraestrutura e AD', ['Domínio, acessos, Linux', 'e auditoria'],
        '<path d="M9 3h6v5H9zM3 16h6v5H3zM15 16h6v5h-6zM12 8v4M6 16v-4h12v4"/>'),
    "gestao-ti": ('Gestão de TI', ['Chamados, ativos e acessos', 'com a TECNO Ti'],
        '<path d="M5 4h14v17H5zM9 2h6v4H9zM9 11h6M9 15h6"/>'),
    "programacao": ('Programação', ['Sistemas e integrações', 'sob demanda'],
        '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>'),
    "sites": ('Sites', ['Desenvolvimento seguro', 'e testes automatizados'],
        '<path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'),
    "servidores": ('Servidores FiveM', ['Arquitetura, deploy', 'e operação'],
        '<path d="M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01M12 7h5M12 17h5"/>'),
    "lojas": ('Lojas', ['Integração Tebex', 'e entrega automatizada'],
        '<path d="M3 4h3l2 11h10l2-8H7M10 19.500h.01M16 19.500h.01"/>'),
    "discord": ('Discord', ['Integração de logs', 'e auditoria, com parceiro'],
        '<path d="M4 5h16v11H11l-5 4v-4H4zM9 10.500h.01M15 10.500h.01"/>'),
}
TITULOS = {
    't-habilidades': 'Competências',
    't-faco': 'Serviços',
    't-seguranca': 'Segurança: análise, correção e monitoramento',
    't-conhecimento': 'Stack técnica',
    't-trabalhos': 'Projetos',
    't-fivem': 'Também atendo: FiveM',
    't-contato': 'Contato',
}
BOTOES = {"b-whats": "Solicitar proposta", "b-site": "Site", "b-linkedin": "LinkedIn", "b-email": "E-mail"}

FONTE = TTFont(RAIZ / "anybody-titulo.ttf")
GLIFOS, MAPA, CORPO = FONTE.getGlyphSet(), FONTE.getBestCmap(), FONTE["head"].unitsPerEm


def largura(s, tam):
    return sum(GLIFOS[MAPA[ord(c)]].width for c in s) * tam / CORPO


def titulo_em(x, y, s, tam, cor, limite=None):
    """Título na letra da marca, em contorno: o GitHub não carrega fonte. Encolhe se passar do limite."""
    if limite and largura(s, tam) > limite:
        tam *= limite / largura(s, tam)
    k, partes = tam / CORPO, []
    for c in s:
        pena = SVGPathPen(GLIFOS, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        GLIFOS[MAPA[ord(c)]].draw(TransformPen(pena, (k, 0, 0, -k, x, y)))
        partes.append(pena.getCommands())
        x += GLIFOS[MAPA[ord(c)]].width * k
    return f'<path d="{"".join(partes)}" fill="{cor}"/>'


def txt(x, y, s, tam, cor, peso=400, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{tam}" font-weight="{peso}" fill="{cor}"{extra}>{escape(s)}</text>'


def svg(nome, larg, alt, titulo, corpo):
    (SAIDA / f"{nome}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{alt}" viewBox="0 0 {larg} {alt}" role="img" aria-label="{escape(titulo, quote=True)}">'
        f"<title>{escape(titulo)}</title>{''.join(corpo)}</svg>\n", encoding="utf-8", newline="\n")


def caixa(larg, alt, fundo, borda=None):
    traco = f' stroke="{borda}" stroke-width="2"' if borda else ""
    return f'<rect x="1" y="1" width="{larg - 2}" height="{alt - 2}" fill="{fundo}"{traco}/>'


# Símbolo: oito partes, cada uma maior que a anterior.
def raio(i, r1):
    return r1 * (21 / 60) ** (1 - i / 7)


def simbolo(cx, cy, r1):
    g, partes = r1 * 1.3 / 60, []
    for i, cor in enumerate(CLAROS):
        r, a, b = raio(i, r1), math.radians(i * 45 - 90), math.radians(i * 45 - 45)
        d, k, m = g / math.sin(math.pi / 8), math.sqrt(raio(i, r1) ** 2 - g * g), (a + b) / 2
        pts = [(d * math.cos(m), d * math.sin(m)), (k * math.cos(a) - g * math.sin(a), k * math.sin(a) + g * math.cos(a)),
               (k * math.cos(b) + g * math.sin(b), k * math.sin(b) - g * math.cos(b))]
        v, p, q = [f"{cx + x:.1f} {cy + y:.1f}" for x, y in pts]
        partes.append(f'<path d="M{v}L{p}A{r:.1f} {r:.1f} 0 0 1 {q}z" fill="{cor}"/>')
    return "".join(partes)


def pontos(cx, cy, r1):
    acaso, saida = random.Random(7), []
    while len(saida) < CONTRIBUICOES:
        x, y = acaso.uniform(-r1, r1), acaso.uniform(-r1, r1)
        ang = (math.degrees(math.atan2(y, x)) + 450) % 360
        i, dentro = int(ang // 45), math.radians(ang % 45)
        d = math.hypot(x, y)
        if d < raio(i, r1) and d * math.sin(min(dentro, math.pi / 4 - dentro)) > r1 * .03:
            saida.append(f"M{cx + x:.1f} {cy + y:.1f}h2.4")
    return f'<path d="{"".join(saida)}" stroke="{BRANCO}" stroke-width="2.4"/>'


def etiqueta(x, y, s, esc=1.0):
    cheio = s in NO_AR
    larg, alt = round((len(s) * 6.8 + 22) * esc), round(24 * esc)
    return (f'<rect x="{x}" y="{y}" width="{larg}" height="{alt}" fill="{AZUL if cheio else "none"}" stroke="{AZUL if cheio else SUAVE}"/>'
            + txt(x + larg / 2, y + alt * 0.69, s, 12.5 * esc, BRANCO if cheio else SUAVE, 600, ' text-anchor="middle"'))


def banner():
    frase = "Lukas Gabriel, AiProspera: segurança, infraestrutura, sistemas e automação"
    svg("banner", 1200, 420, frase, [
        f'<rect width="1200" height="420" fill="{AZUL}"/>', pontos(990, 218, 196),
        simbolo(76, 78, 27), titulo_em(116, 88, "AiProspera", 28, BRANCO),
        titulo_em(50, 262, "Lukas Gabriel", 82, BRANCO, 700),
        txt(54, 322, "Segurança, infraestrutura, sistemas e automação", 29, BRANCO, 600),
        txt(54, 366, "Cada ponto é uma das 3.089 contribuições em 12 meses", 22, NEVOA)])


def main():
    SAIDA.mkdir(exist_ok=True)
    banner()
    svg("traco", 24, 16, "", [f'<rect y="5" width="22" height="6" fill="{AZUL}"/>'])
    for nome, s in BOTOES.items():
        cheio = nome == "b-whats"
        svg(nome, 280, 72, s, [caixa(280, 72, AZUL if cheio else TINTA, AZUL if cheio else SUAVE),
                               txt(140, 46, s, 28, BRANCO, 600, ' text-anchor="middle"')])
    for nome, s in TITULOS.items():
        svg(nome, 1200, 92, s, [f'<rect width="1200" height="92" fill="{TINTA}"/><rect y="84" width="1200" height="8" fill="{AZUL}"/>',
                                titulo_em(30, 56, s, 38, BRANCO, 1140)])
    for nome, (titulo, linhas, icone) in SERVICOS.items():
        svg(nome, 560, 210, f"{titulo}: {' '.join(linhas)}", [
            f'<rect width="560" height="210" fill="{AZUL}"/>',
            f'<g transform="translate(30 34) scale(2.2)" fill="none" stroke="{BRANCO}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icone}</g>',
            titulo_em(104, 75, titulo, 38, BRANCO, 430), txt(30, 146, linhas[0], 30, NEVOA), txt(30, 184, linhas[1], 30, NEVOA)])
    for nome, (sigla, titulo, linhas, estagio, tec) in PROJETOS.items():
        icone = lambda x, y, t: (f'<rect x="{x}" y="{y}" width="{t}" height="{t}" fill="{AZUL}"/>'
                                 + titulo_em(x + t / 2 - min(largura(sigla, t * .36), t * .8) / 2, y + t * .62, sigla, t * .36, BRANCO, t * .8))
        svg(f"card-{nome}", 440, 176, f"{titulo}. {' '.join(linhas)}. {estagio}", [
            caixa(440, 176, TINTA, BORDA), icone(20, 22, 48),
            titulo_em(84, 41, titulo, 18, BRANCO, 338), txt(84, 67, linhas[0], 14.5, SUAVE), txt(84, 88, linhas[1], 14.5, SUAVE),
            etiqueta(84, 102, estagio), txt(84, 151, tec, 13, CEU)])
        svg(f"topo-{nome}", 1000, 210, f"{titulo}. {' '.join(linhas)}. {estagio}", [
            f'<rect width="1000" height="210" fill="{TINTA}"/><rect width="10" height="210" fill="{AZUL}"/>', icone(48, 48, 84),
            titulo_em(160, 82, titulo, 36, BRANCO, 790), txt(160, 118, " ".join(linhas), 22, SUAVE), etiqueta(160, 144, estagio, 1.25)])
    for nome, (titulo, linhas, frase) in AREAS.items():
        svg(f"area-{nome}", 180, 112, f"{titulo}: {' '.join(linhas)}", [
            f'<rect width="180" height="112" fill="{AZUL}"/>', titulo_em(14, 38, titulo, 17, BRANCO, 154),
            txt(14, 67, linhas[0], 14.5, NEVOA), txt(14, 88, linhas[1], 14.5, NEVOA)])
        svg(f"topo-{nome}", 1000, 190, f"{titulo}. {' '.join(frase)}", [
            f'<rect width="1000" height="190" fill="{AZUL}"/>', titulo_em(48, 82, titulo, 42, BRANCO, 900),
            txt(48, 126, frase[0], 23, NEVOA), txt(48, 157, frase[1], 23, NEVOA)])
    print(len(list(SAIDA.glob("*.svg"))), "imagens em", SAIDA.name)


if __name__ == "__main__":
    main()
