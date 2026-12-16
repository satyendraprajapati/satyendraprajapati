"""
build_assets.py - creates the self-hosted SVG images used in the profile README.

Why self-hosted?
  External badge/image services sometimes go down or get rate-limited.
  These SVG files live inside this repo, so they always load.

How to use:
  python scripts/build_assets.py
  (No extra packages needed - only Python's standard library.)

Edit the DATA section below to change text, skills or projects, then run again.
Brand icon shapes come from Simple Icons (CC0 licence) - see scripts/icons.json.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((Path(__file__).parent / "icons.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- THEME
BG = "#0D1117"        # GitHub dark background
CARD = "#161B22"      # card background
BORDER = "#30363D"    # card border
TEXT = "#E6EDF3"      # main text
MUTED = "#8B949E"     # secondary text
BLUE = "#3B82F6"
PURPLE = "#8B5CF6"
CYAN = "#06B6D4"
SANS = "'Segoe UI', Inter, system-ui, -apple-system, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, 'Courier New', monospace"

# ---------------------------------------------------------------- DATA
NAME = "Satyendra Prajapati"
ROLE = "Data Analyst  ·  BI & MIS Reporting  ·  Full-Stack Builder"
CHIPS = ["Excel & Power Query", "Power BI", "SQL", "Python & Pandas", "React · Node.js"]

TYPING_LINES = [
    "Turning raw sales and plant data into decisions.",
    "Excel · Power Query · Power BI · SQL · Python",
    "Building web tools that automate MIS reporting.",
    "10 years in data, MIS and sales operations.",
]

# Skill groups. Levels are honest: change them as you grow.
SKILL_GROUPS = [
    ("PROFESSIONAL", "used daily at work", CYAN,
     ["excel", "powerquery", "powerbi"]),
    ("PROJECT EXPERIENCE", "built real projects, still growing", BLUE,
     ["sqlserver", "postgresql", "python", "pandas", "numpy", "javascript",
      "react", "nodedotjs", "express", "nextdotjs", "fastapi"]),
    ("LEARNING NOW", "actively improving", PURPLE,
     ["mongodb", "typescript"]),
    ("TOOLS", "how I work", MUTED,
     ["git", "github", "vscode", "githubactions", "claude"]),
]

JOURNEY = [
    ("2015", "Customer Care", "Aegis Ltd."),
    ("2017", "Data Management", "SIN Denim Clothing Culture"),
    ("2018", "Data Analyst", "Banswara Garments"),
    ("2024", "Sales Coordinator · MIS & Data", "Switz International"),
    ("2026", "BI + Full-Stack Projects", "Sales, plant and procurement MIS"),
]

# (file, title, status, line1, line2, stack, footnote)
PROJECTS = [
    ("blog", "Data Analyst Blog", "LIVE",
     "React blog with 600+ articles on Excel, Power BI,",
     "SQL and Python. RSS, sitemap and CI on every push.",
     ["React", "Vite", "Tailwind", "Markdown", "GitHub Actions"], "179 commits · deployed on Vercel"),
    ("sfa", "SFA + DMS", "IN PROGRESS",
     "Sales Force Automation + Distribution Management:",
     "masters, orders, 10+ sales reports, Excel/PDF export.",
     ["Next.js", "TypeScript", "SQL Server", "Prisma", "NextAuth"], "Role-based access · CI pipeline"),
    ("shopsmart", "ShopSmart Retail Analytics", "CASE STUDY",
     "Why is revenue growing but profit flat? SQL KPIs,",
     "Python EDA, Excel checks and a Power BI blueprint.",
     ["SQL", "Python", "Pandas", "Excel", "Power BI"], "Synthetic dataset · 25+ SQL queries"),
    ("churn", "SaaS Churn & Revenue Analytics", "CASE STUDY",
     "Finds churn drivers, sizes at-risk revenue and",
     "recommends retention actions with clear owners.",
     ["Python", "Pandas", "NumPy", "Matplotlib"], "Synthetic dataset · 6 chart panels"),
    ("mis", "MIS SaaS — Excel to Dashboard", "PROTOTYPE",
     "Upload a sales Excel file, auto-detect columns,",
     "get an instant KPI dashboard. Built for Indian SMEs.",
     ["FastAPI", "React", "TypeScript", "PostgreSQL"], "JWT auth · column detection"),
    ("store", "Digital Notes & Books Store", "LIVE",
     "Full-stack store for digital notes: catalog, cart,",
     "Razorpay payments, My Purchases, admin dashboard.",
     ["React", "Node.js", "Express", "PostgreSQL", "Razorpay"], "Google sign-in · deployed on Vercel"),
]


# ---------------------------------------------------------------- ICONS
def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def simple_icon(slug):
    ic = ICONS[slug]
    color = "#" + ic["hex"] if lum(ic["hex"]) > 0.25 else TEXT  # dark logos -> light
    return ic["title"], color, f'<path d="{ic["path"]}"/>'


# Generic glyphs for tools whose logos are not in Simple Icons.
CUSTOM = {
    "excel": ("Microsoft Excel", "#21A366",
              '<rect x="3" y="3" width="18" height="18" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/>'
              '<path d="M3 9h18M3 15h18M9 3v18" stroke="currentColor" stroke-width="2"/>'),
    "powerquery": ("Power Query", "#2D9CDB",
                   '<path d="M3 4h18l-7 8.2V19l-4 2v-8.8z"/>'),
    "powerbi": ("Power BI · DAX", "#F2C811",
                '<rect x="3" y="12" width="4.5" height="9" rx="1.2"/><rect x="9.75" y="7" width="4.5" height="14" rx="1.2"/>'
                '<rect x="16.5" y="2.5" width="4.5" height="18.5" rx="1.2"/>'),
    "sqlserver": ("SQL Server", "#E5534B",
                  '<ellipse cx="12" cy="5" rx="8" ry="3"/>'
                  '<path d="M4 7.5v4c0 1.7 3.6 3 8 3s8-1.3 8-3v-4c-1.6 1.3-4.6 2-8 2s-6.4-.7-8-2z"/>'
                  '<path d="M4 14v4.5c0 1.7 3.6 3 8 3s8-1.3 8-3V14c-1.6 1.3-4.6 2-8 2s-6.4-.7-8-2z"/>'),
    "vscode": ("VS Code", "#3B9EF0",
               '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16" fill="none" stroke="currentColor" '
               'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'),
    "claude": ("Claude Code (AI-assisted)", "#D97757", None),
}


def icon(slug):
    if slug in CUSTOM and CUSTOM[slug][2]:
        return CUSTOM[slug]
    title, color, body = simple_icon(slug)
    if slug in CUSTOM:
        title, color = CUSTOM[slug][0], CUSTOM[slug][1]
    return title, color, body


# ---------------------------------------------------------------- SVG HELPERS
def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{body}</svg>\n')


GRAD = (f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{BLUE}"/><stop offset=".5" stop-color="{PURPLE}"/>'
        f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>')


def write(name, content):
    path = ASSETS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


# ---------------------------------------------------------------- 1. BANNER
def banner():
    w, h = 1200, 320
    grid = "".join(f'<path d="M{x} 0V{h}" />' for x in range(0, w + 1, 40)) + \
           "".join(f'<path d="M0 {y}H{w}" />' for y in range(0, h + 1, 40))
    # small rising "data line" with animated drawing
    pts = [(720, 250), (780, 228), (840, 238), (900, 196), (960, 206), (1020, 160), (1080, 168), (1140, 112)]
    line = " ".join(f"{x},{y}" for x, y in pts)
    area = f"M720,280 L{line.replace(' ', ' L')} L1140,280 Z"
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{BG}" stroke="{CYAN}" stroke-width="2.5" '
                   f'class="dot" style="animation-delay:{1.2 + i * 0.12:.2f}s"/>' for i, (x, y) in enumerate(pts))
    bars = "".join(f'<rect x="{730 + i * 52}" y="{280 - hgt}" width="26" height="{hgt}" rx="4" fill="url(#bar)" '
                   f'class="bar" style="animation-delay:{i * 0.08:.2f}s"/>'
                   for i, hgt in enumerate([30, 44, 38, 62, 56, 84, 78, 104]))
    chips, x = "", 64
    for c in CHIPS:
        cw = 22 + len(c) * 8.2
        chips += (f'<rect x="{x}" y="220" width="{cw:.0f}" height="32" rx="16" fill="{CARD}" stroke="{BORDER}"/>'
                  f'<text x="{x + cw / 2:.0f}" y="241" text-anchor="middle" class="chip">{escape(c)}</text>')
        x += cw + 10
    body = f"""
<defs>{GRAD}
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1020"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".55"/><stop offset="1" stop-color="{BLUE}" stop-opacity=".08"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".25"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<radialGradient id="glow" cx=".85" cy=".2" r=".6"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".28"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
</defs>
<style>
.chip{{font:600 14px {SANS};fill:{TEXT}}}
.line{{stroke-dasharray:900;stroke-dashoffset:900;animation:draw 2.2s ease-out .4s forwards}}
.dot{{opacity:0;animation:fade .4s ease-out forwards}}
.bar{{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);animation:grow .9s cubic-bezier(.2,.8,.2,1) forwards}}
.area{{opacity:0;animation:fade 1s ease-out 1.6s forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes fade{{to{{opacity:1}}}}
@keyframes grow{{to{{transform:scaleY(1)}}}}
@media (prefers-reduced-motion: reduce){{.line,.dot,.bar,.area{{animation:none;opacity:1;stroke-dashoffset:0;transform:none}}}}
</style>
<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="18" fill="url(#glow)"/>
<g stroke="{BORDER}" stroke-opacity=".35" stroke-width="1">{grid}</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{BORDER}"/>
<rect x="64" y="58" width="56" height="4" rx="2" fill="url(#accent)"/>
<text x="64" y="80" font-family="{MONO}" font-size="14" fill="{CYAN}" dy="10">// hello, world — I'm</text>
<text x="62" y="146" font-family="{SANS}" font-size="56" font-weight="800" fill="{TEXT}">{escape(NAME)}</text>
<text x="64" y="190" font-family="{SANS}" font-size="22" font-weight="600" fill="url(#accent)">{escape(ROLE)}</text>
{chips}
<g>{bars}</g>
<path d="{area}" fill="url(#area)" class="area"/>
<polyline points="{line}" fill="none" stroke="{CYAN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" class="line"/>
{dots}
"""
    write("banner.svg", svg(w, h, body, f"{NAME} — {ROLE}"))


# ---------------------------------------------------------------- 2. TYPING LINE
def typing():
    w, h, fs = 620, 40, 19
    n, per = len(TYPING_LINES), 4.0          # 4 seconds per line
    total = n * per
    cw = fs * 0.6                            # monospace char width (forced by textLength)
    parts, styles = [], []
    for i, t in enumerate(TYPING_LINES):
        tw = len(t) * cw
        x0 = (w - tw) / 2
        a, b = i * per / total * 100, (i + 1) * per / total * 100
        typed, hold = a + 1.6 / total * 100, b - 0.4 / total * 100
        steps = len(t)
        # text is revealed by a growing clip rectangle (typing effect)
        styles.append(
            f"@keyframes t{i}{{0%{{width:0}}{a:.3f}%{{width:0}}{typed:.3f}%{{width:{tw + 4:.0f}px}}"
            f"{hold:.3f}%{{width:{tw + 4:.0f}px}}{min(hold + .01, b):.3f}%{{width:0}}100%{{width:0}}}}"
            f"#m{i}{{animation:t{i} {total:.0f}s linear infinite}}"
            f"@keyframes c{i}{{0%{{opacity:0}}{a:.3f}%{{opacity:0;transform:translateX(0)}}"
            f"{a + .01:.3f}%{{opacity:1;transform:translateX(0)}}{typed:.3f}%{{opacity:1;transform:translateX({tw + 4:.0f}px)}}"
            f"{hold:.3f}%{{opacity:1;transform:translateX({tw + 4:.0f}px)}}{min(hold + .01, b):.3f}%{{opacity:0}}100%{{opacity:0}}}}"
            f"#c{i}{{animation:c{i} {total:.0f}s linear infinite}}")
        parts.append(
            f'<clipPath id="k{i}"><rect id="m{i}" x="{x0:.1f}" y="0" width="0" height="{h}"/></clipPath>'
            f'<text class="ln" x="{x0:.1f}" y="27" textLength="{tw:.0f}" lengthAdjust="spacingAndGlyphs" '
            f'clip-path="url(#k{i})" fill="url(#accent)">{escape(t)}</text>'
            f'<rect id="c{i}" x="{x0 + 2:.1f}" y="9" width="2.5" height="23" fill="{CYAN}" opacity="0"/>')
    style = (f"<style>.ln{{font:600 {fs}px {MONO}}}{''.join(styles)}"
             f"@media (prefers-reduced-motion: reduce){{#m0{{animation:none!important;width:{w}px}}"
             f"[id^=m]:not(#m0),[id^=c]{{animation:none!important}}}}</style>")
    write("typing.svg", svg(w, h, f"<defs>{GRAD}</defs>{style}{''.join(parts)}", " | ".join(TYPING_LINES)))


# ---------------------------------------------------------------- 3. SKILL TILES
def skill_tiles():
    """One small tile per skill. Tiles wrap naturally on phones."""
    tw, th = 176, 40
    alt = []
    for label, sub, color, slugs in SKILL_GROUPS:
        names = []
        for s in slugs:
            title, col, glyph = icon(s)
            short = title.split(" (")[0]
            names.append(short)
            fsz = 14 if len(short) <= 15 else 12.5
            body = (f'<rect x=".5" y=".5" width="{tw - 1}" height="{th - 1}" rx="9" fill="{CARD}" stroke="{BORDER}"/>'
                    f'<rect x="1" y="9" width="3" height="{th - 18}" rx="1.5" fill="{color}"/>'
                    f'<g transform="translate(14,10) scale(0.8333)" fill="{col}" color="{col}">{glyph}</g>'
                    f'<text x="44" y="25.5" font-family="{SANS}" font-size="{fsz}" font-weight="600" fill="{TEXT}">{escape(short)}</text>')
            write(f"skills/{s}.svg", svg(tw, th, body, short))
        alt.append((label, sub, color, list(zip(slugs, names))))
    return alt


# ---------------------------------------------------------------- 4. JOURNEY (vertical)
def journey():
    w, row, top = 420, 62, 26
    h = top * 2 + row * (len(JOURNEY) - 1) + 20
    body = [f'<defs>{GRAD}<linearGradient id="vline" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/>'
            f'<stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs>',
            f'<style>.y{{font:700 14px {MONO};fill:{CYAN}}}.r{{font:700 15px {SANS};fill:{TEXT}}}.o{{font:400 13px {SANS};fill:{MUTED}}}</style>',
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>',
            f'<rect x="88" y="{top + 8}" width="3" height="{row * (len(JOURNEY) - 1)}" rx="1.5" fill="url(#vline)"/>']
    for i, (yr, role, org) in enumerate(JOURNEY):
        y = top + 8 + i * row
        last = i == len(JOURNEY) - 1
        body.append(f'<text x="24" y="{y + 5}" class="y">{yr}</text>')
        body.append(f'<circle cx="89.5" cy="{y}" r="{8 if last else 6.5}" fill="{BG}" stroke="{PURPLE if last else BLUE}" stroke-width="3"/>')
        if last:
            body.append(f'<circle cx="89.5" cy="{y}" r="3" fill="{CYAN}"><animate attributeName="r" values="2.5;5;2.5" dur="2s" repeatCount="indefinite"/></circle>')
        body.append(f'<text x="112" y="{y + 1}" class="r">{escape(role)}</text>')
        body.append(f'<text x="112" y="{y + 20}" class="o">{escape(org)}</text>')
    alt = "Career journey: " + "; ".join(f"{y} {r} ({o})" for y, r, o in JOURNEY)
    write("journey.svg", svg(w, h, "".join(body), alt))


# ---------------------------------------------------------------- 5. PROJECT CARDS
STATUS_COLOR = {"LIVE": "#3FB950", "IN PROGRESS": BLUE, "CASE STUDY": CYAN, "PROTOTYPE": PURPLE}


def project_cards():
    w, h = 420, 176
    for key, title, status, l1, l2, stack, foot in PROJECTS:
        sc = STATUS_COLOR[status]
        sw = 16 + len(status) * 6.9
        chips, x = [], 20
        for s in stack:
            cw = 14 + len(s) * 6.3
            chips.append(f'<rect x="{x:.0f}" y="112" width="{cw:.0f}" height="22" rx="11" fill="#1F2937" stroke="{BORDER}"/>'
                         f'<text x="{x + cw / 2:.0f}" y="127" text-anchor="middle" class="c">{escape(s)}</text>')
            x += cw + 6
        body = (f'<defs>{GRAD}</defs><style>.ti{{font:700 16.5px {SANS};fill:{TEXT}}}.d{{font:400 12.8px {SANS};fill:#C9D1D9}}'
                f'.c{{font:600 11px {SANS};fill:{TEXT}}}.f{{font:400 11.5px {SANS};fill:{MUTED}}}.st{{font:700 10px {SANS};letter-spacing:.8px}}</style>'
                f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{CARD}" stroke="{BORDER}"/>'
                f'<rect x="20" y="0" width="64" height="3" rx="1.5" fill="url(#accent)"/>'
                f'<text x="20" y="38" class="ti">{escape(title)}</text>'
                f'<rect x="{w - 20 - sw:.0f}" y="22" width="{sw:.0f}" height="20" rx="10" fill="{sc}" fill-opacity=".15" stroke="{sc}" stroke-opacity=".6"/>'
                f'<text x="{w - 20 - sw / 2:.0f}" y="36" text-anchor="middle" class="st" fill="{sc}">{status}</text>'
                f'<text x="20" y="66" class="d">{escape(l1)}</text><text x="20" y="86" class="d">{escape(l2)}</text>'
                + "".join(chips) +
                f'<text x="20" y="160" class="f">{escape(foot)}</text>')
        write(f"cards/{key}.svg", svg(w, h, body, f"{title} ({status.lower()}): {l1} {l2} Stack: {', '.join(stack)}."))


# ---------------------------------------------------------------- 6. LINK BUTTONS
LINKS = {
    "linkedin": ("LinkedIn", "#3B9EF0",
                 '<rect x="2" y="2" width="20" height="20" rx="4"/><text x="12" y="17.2" text-anchor="middle" '
                 f'font-family="{SANS}" font-size="13" font-weight="800" fill="{CARD}">in</text>'),
    "blog": ("Blog", CYAN, '<circle cx="5.5" cy="18.5" r="2.5"/><path d="M3 10.5a10.5 10.5 0 0 1 10.5 10.5h-3A7.5 7.5 0 0 0 3 13.5z"/>'
             '<path d="M3 3.5A17.5 17.5 0 0 1 20.5 21h-3A14.5 14.5 0 0 0 3 6.5z"/>'),
    "portfolio": ("Portfolio", PURPLE, '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/>'
                  '<path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18" fill="none" stroke="currentColor" stroke-width="1.8"/>'),
    "resume": ("Resume", BLUE, '<path d="M6 2h8l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
               '<path d="M9 12h7M9 16h7M14 2v5h5" fill="none" stroke="currentColor" stroke-width="2"/>'),
    "email": ("Email", "#EA4335", '<rect x="2" y="5" width="20" height="14" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/>'
              '<path d="M3 6.5l9 6.5 9-6.5" fill="none" stroke="currentColor" stroke-width="2"/>'),
}


def link_buttons():
    w, h = 148, 38
    for key, (label, col, glyph) in LINKS.items():
        body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="19" fill="{CARD}" stroke="{BORDER}"/>'
                f'<g transform="translate(16,9) scale(0.8333)" fill="{col}" color="{col}">{glyph}</g>'
                f'<text x="{(44 + w - 14) / 2:.0f}" y="24" text-anchor="middle" font-family="{SANS}" font-size="14" '
                f'font-weight="600" fill="{TEXT}">{label}</text>')
        write(f"links/{key}.svg", svg(w, h, body, label))


# ---------------------------------------------------------------- 7. DIVIDER
def divider():
    w, h = 1000, 12
    body = (f'<defs>{GRAD}</defs><rect x="0" y="5" width="{w}" height="2" rx="1" fill="url(#accent)" opacity=".7"/>'
            f'<circle cx="{w / 2}" cy="6" r="4" fill="{BG}" stroke="{PURPLE}" stroke-width="2"/>')
    write("divider.svg", svg(w, h, body, "section divider"))


# ---------------------------------------------------------------- 8. PLACEHOLDERS
def placeholders():
    """Shown until the daily workflow creates the real stats cards (fallback)."""
    msg = "Stats appear after the first daily refresh"
    for name in ["0-profile-details", "1-repos-per-language", "2-most-commit-language", "3-stats", "4-productive-time"]:
        w, h = (700, 200) if name == "0-profile-details" else (340, 200)  # same size as the real cards
        body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
                f'<text x="{w / 2}" y="{h / 2}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{MUTED}">{msg}</text>')
        if not (ASSETS / f"generated/cards/{name}.svg").exists():
            write(f"generated/cards/{name}.svg", svg(w, h, body, msg))
    for name in ["snake-dark", "snake-light"]:
        w, h = 880, 192
        body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
                f'<text x="{w / 2}" y="{h / 2}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{MUTED}">Contribution animation appears after the first workflow run</text>')
        if not (ASSETS / f"generated/{name}.svg").exists():
            write(f"generated/{name}.svg", svg(w, h, body, "contribution graph placeholder"))


if __name__ == "__main__":
    banner()
    typing()
    skill_tiles()
    journey()
    project_cards()
    link_buttons()
    divider()
    placeholders()
