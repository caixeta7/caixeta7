"""Gera assets/stats.svg (card estilo neofetch) com dados públicos do GitHub.

Uso:  GITHUB_TOKEN=... python assets/stats.py      -> sobrescreve assets/stats.svg
      python assets/stats.py --check                 -> renderiza dados fixos e valida o SVG
Roda todo dia pela Action .github/workflows/stats.yml. Só biblioteca padrão.
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from xml.etree import ElementTree

from gen import BG, BRIGHT, GREEN, LOCK, pixels

LOGIN = "caixeta7"
OUT = Path(__file__).parent / "stats.svg"
DIM = "#4d8f5a"  # texto secundário
# Escala sequencial de um matiz só (0 contribuições -> máximo), escura -> clara no fundo escuro
SEQ = ["#0c2412", "#0f4d1f", "#13802d", "#19b83a", GREEN]
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
BRT = timezone(timedelta(hours=-3))  # Brasília, sem horário de verão
FONT = '"JetBrains Mono","Cascadia Code",Consolas,"DejaVu Sans Mono",monospace'


def api(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
                                             "Accept": "application/vnd.github+json", "User-Agent": "stats-card"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def inicio_grade(hoje):
    """Domingo de 52 semanas atrás: a grade vai dele até hoje (53 colunas)."""
    return hoje - timedelta(days=(hoje.weekday() + 1) % 7 + 52 * 7)


def coletar(hoje=None):
    # O gráfico de contribuições do GitHub não conta estes commits, então contamos direto dos
    # repositórios próprios, públicos e ativos (sem forks, arquivados e o próprio repo do perfil)
    hoje = hoje or datetime.now(BRT).date()
    ini = inicio_grade(hoje)
    repos = [r for r in api(f"users/{LOGIN}/repos?per_page=100&type=owner")
             if not r["fork"] and not r["archived"] and r["name"] != LOGIN]
    langs, por_dia = {}, {}
    for r in repos:
        for lang, n in api(f"repos/{LOGIN}/{r['name']}/languages").items():
            langs[lang] = langs.get(lang, 0) + n
        page = 1
        while True:
            lote = api(f"repos/{LOGIN}/{r['name']}/commits?since={ini}T03:00:00Z&per_page=100&page={page}")
            for c in lote:
                if (c["author"] or {}).get("login") != LOGIN:  # o filtro ?author= da API não é confiável
                    continue
                d = datetime.fromisoformat(c["commit"]["author"]["date"].replace("Z", "+00:00")).astimezone(BRT).date()
                por_dia[d] = por_dia.get(d, 0) + 1
            if len(lote) < 100:
                break
            page += 1
    dias = [((ini + timedelta(i)).isoformat(), por_dia.get(ini + timedelta(i), 0)) for i in range((hoje - ini).days + 1)]
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "since": int(api(f"users/{LOGIN}")["created_at"][:4]),
        "langs": langs,
        "days": dias,
    }


def render(s, hoje=None):
    hoje = hoje or date.today()
    w, h = 960, 340
    out = []

    # Coluna 1: cadeado em pixel art + linhas do neofetch
    out.append(f'<g fill="{GREEN}" filter="drop-shadow(0 0 4px {GREEN})">{pixels(LOCK, 36, 44, 8)}</g>')
    commits = sum(c for _, c in s["days"])
    ativos = sum(1 for _, c in s["days"] if c)
    linhas = [("repos", f'{s["repos"]} públicos'), ("estrelas", s["stars"]),
              ("commits", f'{commits} em 12 meses'), ("dias ativos", f'{ativos} de {len(s["days"])}'),
              ("no github", f'desde {s["since"]} ({hoje.year - s["since"]} anos)')]
    out.append(f'<text x="140" y="46" class="t b">{LOGIN}<tspan fill="{DIM}">@github</tspan></text>')
    out.append(f'<text x="140" y="62" class="t d">{"─" * 22}</text>')
    for i, (k, v) in enumerate(linhas):
        out.append(f'<text x="140" y="{86 + i * 22}" class="t"><tspan class="k">{k}</tspan>'
                   f'<tspan x="276" class="b">{v}</tspan></text>')

    # Coluna 2: linguagens por bytes de código (magnitude -> barras de um matiz só, rótulo direto)
    total = sum(s["langs"].values()) or 1
    top = sorted(s["langs"].items(), key=lambda kv: -kv[1])[:6]
    resto = total - sum(n for _, n in top)
    if resto / total >= 0.005:
        top.append(("Outras", resto))
    x0, bw = 560, 216
    out.append(f'<text x="{x0}" y="46" class="t b">linguagens<tspan fill="{DIM}"> · bytes de código</tspan></text>')
    for i, (lang, n) in enumerate(top):
        y, pct = 64 + i * 22, n / total
        out.append(f'<text x="{x0}" y="{y + 12}" class="t k">{lang[:12]}</text>'
                   f'<rect x="{x0 + 112}" y="{y + 2}" width="{bw}" height="12" rx="2" fill="{SEQ[0]}"/>'
                   f'<rect x="{x0 + 112}" y="{y + 2}" width="{max(2, bw * pct):.1f}" height="12" rx="2" fill="{GREEN}">'
                   f'<title>{lang}: {pct:.1%}</title></rect>'
                   f'<text x="{w - 36}" y="{y + 12}" class="t b" text-anchor="end">{pct:.0%}</text>')

    # Linha de baixo: mapa de contribuições (semanas em colunas, domingo em cima)
    dias = s["days"]
    nz = sorted(c for _, c in dias if c)
    cortes = [nz[int(len(nz) * q)] for q in (.25, .5, .75)] if nz else []
    cel, gap, mx, my = 13, 3, 60, 214
    semanas = [dias[i:i + 7] for i in range(0, len(dias), 7)]
    mes_ant = None
    for wi, sem in enumerate(semanas):
        for di, (d, c) in enumerate(sem):
            nivel = 0 if not c else 1 + sum(c > k for k in cortes)
            out.append(f'<rect x="{mx + wi * (cel + gap)}" y="{my + di * (cel + gap)}" width="{cel}" height="{cel}" '
                       f'rx="2" fill="{SEQ[nivel]}"><title>{d}: {c}</title></rect>')
        m = int(sem[0][0][5:7])
        if m != mes_ant and sem[0][0][8:] <= "07" and wi < len(semanas) - 2:
            out.append(f'<text x="{mx + wi * (cel + gap)}" y="{my - 8}" class="t d s">{MESES[m - 1]}</text>')
        mes_ant = m
    for di, nome in ((1, "seg"), (3, "qua"), (5, "sex")):
        out.append(f'<text x="{mx - 8}" y="{my + di * (cel + gap) + 10}" class="t d s" text-anchor="end">{nome}</text>')
    lx = mx + len(semanas) * (cel + gap) - 5 * (cel + gap) - 3
    out.append(f'<text x="{lx - 8}" y="{h - 8}" class="t d s" text-anchor="end">menos</text>')
    for i, cor in enumerate(SEQ):
        out.append(f'<rect x="{lx + i * (cel + gap)}" y="{h - 19}" width="{cel}" height="{cel}" rx="2" fill="{cor}"/>')
    out.append(f'<text x="{lx + 5 * (cel + gap) + 5}" y="{h - 8}" class="t d s">mais</text>')

    resumo = (f'{LOGIN}: {s["repos"]} repositórios públicos, {commits} commits '
              f'em {ativos} dias nos últimos 12 meses; linguagens: ' + ", ".join(f"{l} {n / total:.0%}" for l, n in top))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{resumo}">
<title>{resumo}</title>
<style>
  .t {{ font: 14px {FONT}; fill: {GREEN}; }} .b {{ fill: {BRIGHT}; }} .k {{ fill: {GREEN}; }}
  .d {{ fill: {DIM}; }} .s {{ font-size: 11px; }}
  .cur {{ animation: blink 1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0 }} }}
  @media (prefers-reduced-motion: reduce) {{ .cur {{ animation: none; }} }}
</style>
<rect width="{w}" height="{h}" rx="10" fill="{BG}" stroke="{GREEN}" stroke-opacity=".35"/>
<text x="36" y="22" class="t d s">$ neofetch --github</text><rect class="cur" x="166" y="12" width="7" height="12" fill="{GREEN}"/>
{"".join(out)}
</svg>'''


def check():
    hoje = date(2026, 12, 9)
    ini = inicio_grade(hoje)
    assert ini.weekday() == 6 and (hoje - ini).days == 367, ini  # domingo; quarta da 53ª semana
    dias = [((ini + timedelta(i)).isoformat(), (i * 7) % 11 if i % 3 else 0) for i in range(368)]
    svg = render({"repos": 11, "stars": 1, "since": 2021,
                  "langs": {"Python": 500, "PowerShell": 300, "TypeScript": 150, "HTML": 40, "CSS": 6, "VBScript": 3,
                            "Shell": 10, "Batchfile": 20}, "days": dias}, hoje)
    root = ElementTree.fromstring(svg)  # XML válido
    cells = [r for r in root.iter("{http://www.w3.org/2000/svg}rect") if r.find("{http://www.w3.org/2000/svg}title") is not None]
    assert len(cells) == 368 + 7, len(cells)  # 53 semanas + 7 barras de linguagem (6 + Outras)
    assert "Python 49%" in svg and "Outras" in svg and "jan" in svg and "desde 2021 (5 anos)" in svg and "de 368" in svg
    fills = {r.get("fill") for r in cells[7:]}
    assert fills <= set(SEQ) and len(fills) == 5, fills  # todos os níveis da escala aparecem
    print("ok")
    return svg


if __name__ == "__main__":
    if "--check" in sys.argv:
        svg = check()
        if len(sys.argv) > 2:
            Path(sys.argv[2]).write_text(svg, encoding="utf-8")
    else:
        OUT.write_text(render(coletar()), encoding="utf-8")
        print(f"stats.svg atualizado ({OUT.stat().st_size} bytes)")
