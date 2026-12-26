from pathlib import Path

DURATION = 9
WIDTH = 860
HEIGHT = 300
THEMES = {
    "dark": {
        "bg": "#16181d", "dot": "#2b2f38", "node": "#22262e", "line": "#4b515e",
        "text": "#eceef2", "muted": "#9aa1ae", "accent": "#ff8a3d", "ok": "#4cc38a",
    },
    "light": {
        "bg": "#f7f6f3", "dot": "#dcd9d2", "node": "#ffffff", "line": "#b3afa6",
        "text": "#22242a", "muted": "#6a6d75", "accent": "#e2600f", "ok": "#1f8f5a",
    },
}
ICONS = {
    "idea": '<circle cx="0" cy="-4" r="11"/><path d="M-5 11H5M-3 16H3"/>',
    "code": '<path d="M-7 -10L-17 0L-7 10M7 -10L17 0L7 10M3 -14L-3 14"/>',
    "agent": '<rect x="-14" y="-9" width="28" height="21" rx="5"/><path d="M0 -9V-16M-6 0V3M6 0V3"/>',
    "release": '<path d="M-15 -7L0 -15L15 -7V9L0 17L-15 9ZM-15 -7L0 1L15 -7M0 1V17"/>',
}
NODES = [
    {"icon": "idea", "label": "Idea", "x": 88, "y": 100, "w": 80, "start": 0.03, "end": 0.12},
    {"icon": "code", "label": "Code", "x": 278, "y": 140, "w": 80, "start": 0.22, "end": 0.33},
    {"icon": "agent", "label": "AI agent", "x": 510, "y": 100, "w": 184, "start": 0.42, "end": 0.62},
    {"icon": "release", "label": "Release", "x": 762, "y": 140, "w": 80, "start": 0.72, "end": 0.82},
]
TOOLS = [("RAG", 448), ("Memory", 510), ("Tools", 572)]


def edge(first, second):
    ax, ay = first["x"] + first["w"] / 2, first["y"]
    bx, by = second["x"] - second["w"] / 2, second["y"]
    middle = (ax + bx) / 2
    return f"M{ax:g} {ay}C{middle:g} {ay} {middle:g} {by} {bx:g} {by}"


def window(attribute, off, on, start, end):
    times = f"0;{start:g};{start + 0.01:g};{end:g};{end + 0.01:g};1"
    return (
        f'<animate attributeName="{attribute}" values="{off};{off};{on};{on};{off};{off}" keyTimes="{times}" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>'
    )


def draw_edge(first, second, theme):
    path = edge(first, second)
    start, end = first["end"], second["start"]
    return (
        f'<path d="{path}" fill="none" stroke="{theme["line"]}" stroke-width="2.5"/>'
        f'<g class="motion"><path d="{path}" pathLength="1" fill="none" stroke="{theme["accent"]}" stroke-width="3" '
        'stroke-dasharray="1 1" stroke-dashoffset="1">'
        f'<animate attributeName="stroke-dashoffset" values="1;1;0;0;1" keyTimes="0;{start:g};{end:g};.96;1" '
        f'calcMode="linear" dur="{DURATION}s" repeatCount="indefinite"/>{window("opacity", 0, 1, start, 0.94)}</path>'
        f'<circle r="6" fill="{theme["accent"]}" opacity="0">'
        f'<animateMotion path="{path}" keyPoints="0;0;1;1" keyTimes="0;{start:g};{end:g};1" calcMode="linear" '
        f'dur="{DURATION}s" repeatCount="indefinite"/>{window("opacity", 0, 1, start, end)}</circle></g>'
    )


def draw_node(node, theme):
    left, top = node["x"] - node["w"] / 2, node["y"] - 40
    wide = node["w"] > 80
    icon_x = left + 42 if wide else node["x"]
    label = (
        f'<text x="{left + 74:g}" y="{node["y"] + 6}">{node["label"]}</text>'
        if wide
        else f'<text x="{node["x"]}" y="{node["y"] + 66}" text-anchor="middle">{node["label"]}</text>'
    )
    right = left + node["w"]
    return (
        f'<rect x="{left:g}" y="{top}" width="{node["w"]}" height="80" rx="14" fill="{theme["node"]}" '
        f'stroke="{theme["line"]}" stroke-width="2"/>'
        f'<rect class="motion" x="{left:g}" y="{top}" width="{node["w"]}" height="80" rx="14" fill="none" '
        f'stroke="{theme["accent"]}" stroke-width="3.5" opacity="0">{window("opacity", 0, 1, node["start"], node["end"])}</rect>'
        f'<g transform="translate({icon_x:g} {node["y"]})" fill="none" stroke="{theme["accent"]}" stroke-width="3" '
        f'stroke-linecap="round" stroke-linejoin="round">{ICONS[node["icon"]]}</g>{label}'
        f'<g class="done" transform="translate({right - 6:g} {top + 6})" opacity="0">'
        f'{window("opacity", 0, 1, node["end"], 0.94)}<circle r="11" fill="{theme["ok"]}"/>'
        f'<path d="M-5 0L-1.5 4L5 -4" fill="none" stroke="{theme["bg"]}" stroke-width="2.5" '
        'stroke-linecap="round" stroke-linejoin="round"/></g>'
    )


def draw_tool(label, x, theme):
    agent = NODES[2]
    path = f"M{x} 198V140"
    return (
        f'<path d="{path}" stroke="{theme["line"]}" stroke-width="2" stroke-dasharray="5 5"/>'
        f'<path class="motion" d="{path}" stroke="{theme["accent"]}" stroke-width="2.5" stroke-dasharray="5 5" opacity="0">'
        f'{window("opacity", 0, 1, agent["start"], agent["end"])}'
        '<animate attributeName="stroke-dashoffset" from="20" to="0" dur=".7s" repeatCount="indefinite"/></path>'
        f'<circle cx="{x}" cy="212" r="14" fill="{theme["node"]}" stroke="{theme["line"]}" stroke-width="2"/>'
        f'<circle cx="{x}" cy="212" r="4.5" fill="{theme["accent"]}"/>'
        f'<text class="small" x="{x}" y="250" text-anchor="middle">{label}</text>'
    )


def build(theme):
    style = (
        "text{font:600 18px system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;fill:" + theme["text"] + "}"
        ".small{font-size:15px;font-weight:500;fill:" + theme["muted"] + "}"
        "@media (prefers-reduced-motion:reduce){.motion{display:none}.done{opacity:1!important}}"
    )
    parts = [draw_edge(first, second, theme) for first, second in zip(NODES, NODES[1:])]
    parts += [draw_tool(label, x, theme) for label, x in TOOLS]
    parts += [draw_node(node, theme) for node in NODES]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        'role="img" aria-label="Workflow: idea, code, AI agent with RAG, memory and tools, release">'
        f"<style>{style}</style><defs>"
        '<pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<circle cx="10" cy="10" r="1.3" fill="{theme["dot"]}"/></pattern></defs>'
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="{theme["bg"]}"/>'
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="14" fill="url(#grid)"/>{"".join(parts)}</svg>\n'
    )


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for name, theme in THEMES.items():
        (folder / f"workflow-{name}.svg").write_text(build(theme), encoding="utf-8")
