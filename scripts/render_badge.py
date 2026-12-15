"""Render both terminal badge themes from public contribution data."""
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from itertools import groupby
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
PROFILE = "elielalaw1"
WEEKS = 24
THEMES = {
    "dark": {
        "bg": "#0d1117", "bar": "#161b22", "edge": "#30363d",
        "text": "#e6edf3", "muted": "#9da8b5",
        "portrait": ("#8b8b8b", "#bfbfbf", "#f0f0f0"), "sweep": "#ffffff",
        "lime": "#78d98d", "peach": "#ffaf72", "sky": "#a7d7ff", "violet": "#d2afff",
        "bars": ("#303943", "#487750", "#78d98d", "#65aaf2", "#a4caff"),
    },
    "light": {
        "bg": "#f8fafc", "bar": "#edf1f5", "edge": "#b2beca",
        "text": "#202833", "muted": "#526271",
        "portrait": ("#777777", "#515151", "#252525"), "sweep": "#000000",
        "lime": "#216e39", "peach": "#8f461d", "sky": "#145484", "violet": "#664498",
        "bars": ("#c1ccd6", "#7aa787", "#307c4c", "#2575b9", "#1a5284"),
    },
}


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.levels = {}

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == "td" and {"data-date", "data-level"} <= attributes.keys():
            day = date.fromisoformat(attributes["data-date"])
            level = int(attributes["data-level"])
            if 0 <= level <= 4:
                self.levels[day] = level


def public_levels(start, today):
    levels = {}
    for year in range(start.year, today.year + 1):
        end = min(today, date(year, 12, 31))
        url = f"https://github.com/users/{PROFILE}/contributions?from={year}-01-01&to={end}"
        request = Request(url, headers={"User-Agent": f"{PROFILE}-profile-badge"})
        with urlopen(request, timeout=30) as response:
            parser = ContributionCalendar()
            parser.feed(response.read().decode("utf-8"))
        levels.update(parser.levels)
    missing = [start + timedelta(days=offset) for offset in range((today - start).days + 1)
               if start + timedelta(days=offset) not in levels]
    if missing:
        raise RuntimeError(f"GitHub's public calendar omitted {len(missing)} days")
    return levels


def text(x, y, value, colour, *, size=18, weight=400, align="start"):
    return (
        f'<text x="{x}" y="{y}" fill="{colour}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{align}">{escape(value)}</text>'
    )


def render(theme, portrait, start, levels):
    bg, bar, edge, ink, muted, art, green, orange, blue, purple, bars = (
        theme[key] for key in ("bg", "bar", "edge", "text", "muted", "portrait",
                               "lime", "peach", "sky", "violet", "bars")
    )
    left, right = 441, 1047
    sweep = theme["sweep"]
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="528" viewBox="0 0 1080 528" role="img" aria-labelledby="title description">',
        '<title id="title">Eli El-Alawi · Terminal Profile</title>',
        '<desc id="description">ASCII portrait of Eli El-Alawi. Engineer and Designer, Interaction Design master’s student at Malmö University, and an overview of public GitHub activity over 24 weeks.</desc>',
        '''<style>
          .portrait-sweep { opacity: 0; }
          @media (prefers-reduced-motion: no-preference) {
            .portrait-row {
              animation: assemble .6s cubic-bezier(.2,.65,.3,1) var(--row-delay) both;
            }
            .portrait-sweep { animation: sweep 1.65s linear .08s both; }
            @keyframes assemble {
              0% { opacity: .14; transform: translate(var(--row-offset), -4px); }
              35% { opacity: 1; transform: translate(var(--row-overshoot), 0); }
              65% { opacity: .83; transform: translateX(1px); }
              100% { opacity: 1; transform: translate(0, 0); }
            }
            @keyframes sweep {
              0% { transform: translateY(0); opacity: 0; }
              12% { opacity: .44; }
              86% { opacity: .33; }
              100% { transform: translateY(408px); opacity: 0; }
            }
          }
        </style>''',
        '<defs>',
        '<clipPath id="portrait-frame"><rect x="17" y="58" width="388" height="409"/></clipPath>',
        '<linearGradient id="scan-light" x1="0%" x2="0%" y1="0%" y2="100%">',
        f'<stop offset="0" stop-color="{sweep}" stop-opacity="0"/>',
        f'<stop offset=".93" stop-color="{sweep}" stop-opacity=".12"/>',
        f'<stop offset="1" stop-color="{sweep}" stop-opacity=".72"/>',
        '</linearGradient>',
        '</defs>',
        '<g font-family="Menlo, Monaco, Consolas, monospace">',
        f'<rect x="1" y="1" width="1078" height="526" rx="13" fill="{bg}" stroke="{edge}" stroke-width="2"/>',
        f'<path d="M14 2h1052q12 0 12 12v28H2V14Q2 2 14 2Z" fill="{bar}"/>',
        f'<path d="M14 526h1052q12 0 12-12v-28H2v28q0 12 12 12Z" fill="{bar}"/>',
        f'<path d="M2 42h1076 M2 486h1076 M416 61v404" fill="none" stroke="{edge}"/>',
        '<circle cx="23" cy="22" r="5.5" fill="#ff6058"/>',
        '<circle cx="42" cy="22" r="5.5" fill="#ffbf3e"/>',
        '<circle cx="61" cy="22" r="5.5" fill="#2acb52"/>',
        text(540, 27, "eli@elielalaw1 · ~/profile · zsh", muted, size=15, align="middle"),
        f'<circle cx="988" cy="22" r="3" fill="{green}"/>',
        text(1047, 27, "public", muted, size=14, align="end"),
        '<g clip-path="url(#portrait-frame)">',
        '<g id="portrait-glyphs" font-size="8.75" font-weight="700" xml:space="preserve">',
    ]
    for row_index, (glyphs, colours) in enumerate(portrait):
        if not glyphs.strip():
            continue
        y = 69 + 7.72 * row_index
        offset = 17 if row_index // 4 % 2 else -17
        delay = 95 + row_index * 29
        svg.append(
            f'<g class="portrait-row" style="--row-offset:{offset}px;'
            f'--row-overshoot:{-offset // 5}px;--row-delay:{delay}ms">'
        )
        column = 0
        for tone, group in groupby(zip(glyphs, colours, strict=True), key=lambda pair: pair[1]):
            run = "".join(glyph for glyph, _ in group)
            leading = len(run) - len(run.lstrip())
            visible = run.strip()
            if visible:
                x = 25 + 5.27 * (column + leading)
                encoded = escape(visible).replace(" ", "&#160;")
                svg.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{art[int(tone)]}">{encoded}</text>')
            column += len(run)
        svg.append("</g>")
    svg.extend([
        '</g>',
        '<rect class="portrait-sweep" opacity="0" x="20" y="30" width="380" height="32" fill="url(#scan-light)"/>',
        '</g>',
    ])

    def divider(title, y):
        line_start = left + 12 * len(title) + 10
        svg.append(text(left, y, title, purple, size=20, weight=700))
        svg.append(f'<path d="M{line_start} {y - 6}H{right}" stroke="{edge}"/>')

    def field(label, value, y):
        x1 = left + 10.7 * len(label) + 13
        x2 = right - 10.4 * len(value) - 13
        svg.append(text(left, y, label, orange, size=17))
        if x2 > x1:
            svg.append(f'<path d="M{x1:.1f} {y - 5}H{x2:.1f}" stroke="{edge}" stroke-width="2.5" stroke-dasharray="2 6"/>')
        svg.append(text(right, y, value, blue, size=17, align="end"))

    svg.append(text(left, 84, "eli@elielalaw1", blue, size=22, weight=700))
    svg.append(f'<path d="M650 77H{right}" stroke="{edge}"/>')
    fields = (
        ("Name", "Eli El-Alawi"),
        ("Study", "Interaction Design MSc · Malmö University"),
        ("Role", "Engineer and Designer"),
        ("Based in", "Malmö, Sweden"),
        ("Interests", "Wearables · Sports tech · Sensor data"),
    )
    for index, (label, value) in enumerate(fields):
        field(label, value, 117 + index * 26)

    divider("Public activity", 269)
    svg.append(text(left, 305, "Last 24 weeks", orange, size=17))
    svg.append(f'<path d="M604 311H{right}" stroke="{edge}"/>')
    for week in range(WEEKS):
        intensity = sum(levels.get(start + timedelta(days=week * 7 + day), 0) for day in range(7))
        height = 3 + intensity
        shade = 0 if intensity == 0 else min(4, 1 + intensity // 3)
        svg.append(f'<rect x="{604 + week * 18.6:.1f}" y="{311 - height}" width="12" height="{height}" rx="1.5" fill="{bars[shade]}"/>')

    field("Stack", "TypeScript · React Native · SwiftUI · Arduino", 344)
    divider("Contact", 395)
    field("Portfolio", "elielalaw1.github.io", 425)
    field("LinkedIn", "linkedin.com/in/eli-el-alawi", 451)

    svg.append(f'<rect x="17" y="494" width="77" height="24" rx="4" fill="{green}"/>')
    svg.append(text(55, 511, "main", bg, size=15, align="middle", weight=700))
    svg.append(text(111, 511, "eli@elielalaw1:~$", blue, size=15))
    svg.append(f'<rect x="281" y="498" width="8" height="15" rx="1" fill="{green}"/>')
    svg.append(text(right, 511, "UTF-8   │   github.com/elielalaw1", muted, size=14, align="end"))
    svg.extend(("</g>", "</svg>"))
    return "\n".join(svg) + "\n"


def main():
    today = datetime.now(timezone.utc).date()
    sunday = today - timedelta(days=(today.weekday() + 1) % 7)
    start = sunday - timedelta(weeks=WEEKS - 1)
    levels = public_levels(start, today)
    portrait = json.loads((MEDIA / "badge-portrait-detail.json").read_text(encoding="utf-8"))
    for mode, theme in THEMES.items():
        (MEDIA / f"profile-boot-{mode}.svg").write_text(render(theme, portrait, start, levels), encoding="utf-8")


if __name__ == "__main__":
    main()
