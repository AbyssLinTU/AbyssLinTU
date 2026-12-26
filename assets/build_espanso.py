from pathlib import Path

from build_workflow import THEMES, window

DURATION = 9
WIDTH = 860
HEIGHT = 300
TRIGGER = ":sign"
RESULT = ("Best regards,", "Heorhii Kravchenko")
CHAR = 12
TYPE_START = 0.34
TYPE_STEP = 0.035
EXPAND = 0.58
FINISH = 0.95


def frame(x, width, title, theme):
    dots = "".join(f'<circle cx="{x + 20 + index * 16}" cy="45" r="4.5" fill="{theme["line"]}"/>' for index in range(3))
    return (
        f'<rect x="{x}" y="26" width="{width}" height="248" rx="12" fill="{theme["node"]}" stroke="{theme["line"]}" stroke-width="2"/>'
        f'<path d="M{x} 64H{x + width}" stroke="{theme["line"]}" stroke-width="2"/>{dots}'
        f'<text class="small" x="{x + 72}" y="50">{title}</text>'
    )


def block(x, y, width, title, value, theme):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="70" rx="10" fill="{theme["bg"]}" stroke="{theme["line"]}" stroke-width="2"/>'
        f'<text class="small" x="{x + 16}" y="{y + 27}">{title}</text>'
        f'<text class="code" x="{x + 16}" y="{y + 52}">{value}</text>'
    )


def outline(x, y, width, start, end, theme):
    return (
        f'<rect class="motion" x="{x}" y="{y}" width="{width}" height="70" rx="10" fill="none" stroke="{theme["accent"]}" '
        f'stroke-width="3.5" opacity="0">{window("opacity", 0, 1, start, end)}</rect>'
    )


def draw_editor(theme):
    path = "M178 129C218 129 178 211 218 211"
    return (
        frame(24, 420, "Espanso Studio", theme)
        + f'<path d="{path}" fill="none" stroke="{theme["line"]}" stroke-width="2.5"/>'
        + f'<path class="motion" d="{path}" pathLength="1" fill="none" stroke="{theme["accent"]}" stroke-width="3" '
        'stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0">'
        '<animate attributeName="stroke-dashoffset" values="1;1;0;0" keyTimes="0;.12;.22;1" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>{window("opacity", 0, 1, 0.12, FINISH)}</path>'
        + block(48, 94, 130, "Trigger", TRIGGER, theme)
        + block(218, 176, 202, "Text", RESULT[0], theme)
        + outline(48, 94, 130, 0.03, 0.12, theme)
        + outline(218, 176, 202, 0.22, 0.32, theme)
    )


def draw_message(theme):
    left, baseline = 508, 160
    letters = []
    stops = ["0"]
    positions = [str(left)]
    for index, letter in enumerate(TRIGGER):
        start = TYPE_START + index * TYPE_STEP
        letters.append(
            f'<text class="code motion" x="{left + index * CHAR}" y="{baseline}" opacity="0">{letter}'
            f'{window("opacity", 0, 1, start, EXPAND)}</text>'
        )
        stops.append(f"{start:g}")
        positions.append(str(left + (index + 1) * CHAR))
    stops += [f"{EXPAND:g}", f"{FINISH + 0.01:g}"]
    positions += [str(left + len(RESULT[1]) * CHAR + 2), str(left)]
    lines = "".join(
        f'<text class="code" x="{left}" y="{baseline + index * 30}" textLength="{len(line) * CHAR}">{line}</text>'
        for index, line in enumerate(RESULT)
    )
    return (
        frame(484, 352, "Any app", theme)
        + f'<text class="small" x="{left}" y="112">New message</text>'
        + "".join(letters)
        + f'<g class="done" opacity="0">{window("opacity", 0, 1, EXPAND, FINISH)}'
        f'<rect x="{left - 8}" y="{baseline - 24}" width="{len(RESULT[1]) * CHAR + 16}" height="66" rx="6" fill="{theme["accent"]}" opacity=".14"/>'
        f'{lines}</g>'
        + f'<g class="motion"><rect x="{left}" y="{baseline - 18}" width="2.5" height="23" fill="{theme["accent"]}">'
        f'<animate attributeName="x" calcMode="discrete" values="{";".join(positions)}" keyTimes="{";".join(stops)}" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" calcMode="discrete" values="{baseline - 18};{baseline + 12};{baseline - 18}" '
        f'keyTimes="0;{EXPAND:g};{FINISH + 0.01:g}" dur="{DURATION}s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" calcMode="discrete" values="1;0" dur="1s" repeatCount="indefinite"/></rect></g>'
    )


def build(theme):
    style = (
        "text{font:600 18px system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;fill:" + theme["text"] + "}"
        ".small{font-size:15px;font-weight:500;fill:" + theme["muted"] + "}"
        ".code{font:600 18px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}"
        "@media (prefers-reduced-motion:reduce){.motion{display:none}.done{opacity:1!important}}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        'role="img" aria-label="A macro built in Espanso Studio: typing :sign inserts a signature">'
        f'<style>{style}</style><rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="{theme["bg"]}"/>'
        f"{draw_editor(theme)}{draw_message(theme)}</svg>\n"
    )


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for name, theme in THEMES.items():
        (folder / f"espanso-{name}.svg").write_text(build(theme), encoding="utf-8")
