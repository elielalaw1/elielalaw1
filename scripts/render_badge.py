"""Render both terminal badge themes from public contribution data."""
import base64
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
PROFILE = "elielalaw1"
WEEKS = 24
THEMES = {
    "dark": {
        "bg": "#171b17", "bar": "#212820", "panel": "#1e251e",
        "edge": "#4c5847", "text": "#f3eddb", "muted": "#b9c3ac",
        "lime": "#d9f99a", "peach": "#edae88",
        "levels": ("#2b3629", "#3e5637", "#557e42", "#83ad54", "#c3eb7e"),
    },
    "light": {
        "bg": "#f6f3e8", "bar": "#e6e9d8", "panel": "#edeede",
        "edge": "#a7ad97", "text": "#22281e", "muted": "#4f5c46",
        "lime": "#426b2d", "peach": "#8f4628",
        "levels": ("#dde3d0", "#acc18d", "#83a65f", "#62883f", "#426b2d"),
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


def text(x, y, value, colour, *, size=20, weight=400):
    return (
        f'<text x="{x}" y="{y}" fill="{colour}" font-size="{size}" '
        f'font-weight="{weight}">{escape(value)}</text>'
    )


def render(theme, portrait, start, levels):
    bg, bar, panel, edge, ink, muted, accent, peach, shades = (
        theme[key] for key in ("bg", "bar", "panel", "edge", "text", "muted", "lime", "peach", "levels")
    )
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="516" viewBox="0 0 1080 516" role="img" aria-labelledby="title description">',
        '<title id="title">Eli El-Alawi · Terminal Profile</title>',
        '<desc id="description">Interaction Design master’s student at Malmö University and Founding Engineer and UX Lead at LikeLab. Pixel portrait and public GitHub activity for the last 24 weeks.</desc>',
        '<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">',
        f'<rect x="1" y="1" width="1078" height="514" rx="12" fill="{bg}" stroke="{edge}" stroke-width="2"/>',
        f'<path d="M13 2h1054q11 0 11 11v38H2V13Q2 2 13 2Z" fill="{bar}"/>',
        f'<path d="M2 51h1076" stroke="{edge}"/>',
        f'<circle cx="27" cy="27" r="5" fill="{peach}"/>',
        f'<circle cx="46" cy="27" r="5" fill="{muted}"/>',
        f'<circle cx="65" cy="27" r="5" fill="{accent}"/>',
        text(89, 33, "eli@github · ~/profile", ink, size=17, weight=700),
        text(895, 33, "MALMÖ, SWEDEN", muted, size=17),
        f'<rect x="38" y="86" width="244" height="248" fill="{panel}" stroke="{edge}"/>',
        f'<image x="45" y="93" width="230" height="230" image-rendering="pixelated" href="data:image/png;base64,{portrait}"/>',
        text(318, 105, "$ whoami", accent, size=21, weight=700),
        text(315, 165, "Eli El-Alawi", ink, size=53, weight=800),
        f'<path d="M318 184h721" stroke="{edge}"/>',
    ]
    rows = (
        ("STUDY", "Interaction Design MA · Malmö University"),
        ("WORK", "Founding Engineer & UX Lead · LikeLab"),
        ("STACK", "TypeScript · React Native · SwiftUI · Arduino"),
        ("FOCUS", "Wearables · Sports tech · Sensor data"),
    )
    for index, (label, value) in enumerate(rows):
        y = 220 + 34 * index
        svg.extend((text(318, y, label, peach, size=17, weight=700),
                    text(433, y, value, ink, size=20)))

    svg.extend([
        f'<path d="M38 365h1001" stroke="{edge}"/>',
        text(38, 410, "PUBLIC ACTIVITY", accent, size=18, weight=700),
        text(38, 439, "Last 24 weeks", muted, size=17),
        '<g shape-rendering="crispEdges">',
    ])
    for offset in range(WEEKS * 7):
        day = start + timedelta(days=offset)
        week, weekday = divmod(offset, 7)
        x, y = 318 + 30 * week, 383 + 16 * weekday
        svg.append(f'<rect x="{x}" y="{y}" width="26" height="12" fill="{shades[levels.get(day, 0)]}"/>')
    svg.extend(("</g>", "</g>", "</svg>"))
    return "\n".join(svg) + "\n"


def main():
    today = datetime.now(timezone.utc).date()
    sunday = today - timedelta(days=(today.weekday() + 1) % 7)
    start = sunday - timedelta(weeks=WEEKS - 1)
    levels = public_levels(start, today)
    portrait = base64.b64encode((MEDIA / "badge-portrait.png").read_bytes()).decode("ascii")
    for mode, theme in THEMES.items():
        (MEDIA / f"terminal-{mode}.svg").write_text(render(theme, portrait, start, levels), encoding="utf-8")


if __name__ == "__main__":
    main()
