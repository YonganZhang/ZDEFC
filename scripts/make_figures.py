#!/usr/bin/env python3
"""Generate pure-CSS animated SVG figures with embedded Plus Jakarta Sans & JetBrains Mono.

Outputs:
    assets/overview.svg          (& docs/assets/overview.svg) 13-node ZDEFC Harness flowchart
    assets/walkthrough.svg       three real coding clashes (one keyword / token per node)
    assets/results_frontier.svg  935-episode outcomes, holdout/vendor audit, and 12-repo map
    assets/badge_*.svg           crisp vector badges

Rules enforced:
- Base64-embedded WOFF2 @font-face (Plus Jakarta Sans + JetBrains Mono) -> zero ugly fallback
- One keyword (1-2 words max) per flowchart node -> zero multi-line prose stuffed in boxes
- Minimal periphery (Agent 1, Agent 2, Joint Seal) + rich 10-node ZDEFC Harness Core
- Single-clock pure-CSS @keyframes (zero <script>, zero SMIL) + light/dark + reduced-motion
"""
from __future__ import annotations

import base64
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "figure_data.json").read_text(encoding="utf-8"))

SANS_WOFF2 = base64.b64encode(
    (ROOT / "docs" / "assets" / "fonts" / "plus-jakarta-sans-latin.woff2").read_bytes()
).decode("ascii")
MONO_WOFF2 = base64.b64encode(
    (ROOT / "docs" / "assets" / "fonts" / "jetbrains-mono-latin.woff2").read_bytes()
).decode("ascii")

FONT_SANS = "'ZdefcSans', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'SF Pro Rounded', sans-serif"
FONT_MONO = "'ZdefcMono', 'JetBrains Mono', 'SF Mono', ui-monospace, Menlo, monospace"

BASE_CSS = f"""
  @font-face {{
    font-family: 'ZdefcSans';
    src: url('data:font/woff2;base64,{SANS_WOFF2}') format('woff2');
    font-weight: 400 800;
    font-style: normal;
  }}
  @font-face {{
    font-family: 'ZdefcMono';
    src: url('data:font/woff2;base64,{MONO_WOFF2}') format('woff2');
    font-weight: 400 700;
    font-style: normal;
  }}
  :root {{
    --bg: #ffffff;
    --surface: #f6f8fa;
    --stage: #f8fafc;
    --card: #ffffff;
    --line: #d4dee7;
    --line-strong: #94a3b8;
    --text: #182026;
    --muted: #64748b;
    --faint: #e8eef3;
    --teal: #0e7490;
    --teal-soft: #e4f4f8;
    --teal-rim: #7dd3fc;
    --caramel: #a64b2a;
    --caramel-soft: #fdf0ea;
    --mint: #137333;
    --mint-soft: #e6f4ea;
    --bad: #c5221f;
    --bad-soft: #fce8e6;
    --agent-bg: #f1f5f9;
    --agent-stroke: #64748b;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --bg: #0d1117;
      --surface: #131922;
      --stage: #161d27;
      --card: #1b2330;
      --line: #303946;
      --line-strong: #64748b;
      --text: #e6edf3;
      --muted: #8b949e;
      --faint: #212833;
      --teal: #38bdf8;
      --teal-soft: #102a3a;
      --teal-rim: #0284c7;
      --caramel: #fb923c;
      --caramel-soft: #362013;
      --mint: #4ade80;
      --mint-soft: #122d1e;
      --bad: #f87171;
      --bad-soft: #3b1618;
      --agent-bg: #1c2430;
      --agent-stroke: #8b949e;
    }}
  }}
  text {{ font-family: {FONT_SANS}; fill: var(--text); }}
  .mono {{ font-family: {FONT_MONO}; }}
  .muted {{ fill: var(--muted); }}
  @keyframes flowDash {{
    from {{ stroke-dashoffset: 36; }}
    to {{ stroke-dashoffset: 0; }}
  }}
  .flow {{
    stroke-dasharray: 5 4;
    animation: flowDash 1.5s linear infinite;
  }}
  .flow-slow {{
    stroke-dasharray: 5 5;
    animation: flowDash 2.25s linear infinite;
  }}
  @media (prefers-reduced-motion: reduce) {{
    * {{ animation: none !important; }}
  }}
"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class Timeline:
    """Single-clock CSS keyframe generator."""

    def __init__(self, cycle: float, prefix: str) -> None:
        self.cycle = cycle
        self.prefix = prefix
        self.rules: list[str] = []
        self.count = 0

    def pct(self, sec: float) -> str:
        return f"{max(0.0, min(100.0, 100.0 * sec / self.cycle)):.2f}%"

    def pulse(self, start: float, end: float, peak_opacity: str = "1", base_opacity: str = "0.88") -> str:
        self.count += 1
        name = f"{self.prefix}{self.count}"
        fade = 0.25
        pts = [
            (0.0, f"opacity:{base_opacity}; transform:scale(1)"),
            (max(0.0, start - 0.01), f"opacity:{base_opacity}; transform:scale(1)"),
            (min(self.cycle, start + fade), f"opacity:{peak_opacity}; transform:scale(1.028)"),
            (min(self.cycle, end), f"opacity:{peak_opacity}; transform:scale(1.028)"),
            (min(self.cycle, end + fade), f"opacity:{base_opacity}; transform:scale(1)"),
            (self.cycle, f"opacity:{base_opacity}; transform:scale(1)"),
        ]
        body = " ".join(f"{self.pct(t)} {{ {css} }}" for t, css in pts)
        self.rules.append(f"@keyframes {name}k {{ {body} }}")
        self.rules.append(
            f".{name} {{ animation: {name}k {self.cycle}s ease-in-out infinite; "
            f"transform-box: fill-box; transform-origin: center; }}"
        )
        return name

    def css(self) -> str:
        return "\n  ".join(self.rules)


def svg_wrap(width: int, height: int, aria: str, extra_css: str, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(aria)}">
  <defs>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M1,1.5 L8.5,5 L1,8.5 Z" style="fill: var(--teal)"/>
    </marker>
    <marker id="arr-mint" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M1,1.5 L8.5,5 L1,8.5 Z" style="fill: var(--mint)"/>
    </marker>
    <marker id="arr-caramel" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M1,1.5 L8.5,5 L1,8.5 Z" style="fill: var(--caramel)"/>
    </marker>
    <marker id="arr-muted" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M1,1.5 L8.5,5 L1,8.5 Z" style="fill: var(--line-strong)"/>
    </marker>
    <filter id="softShadow" x="-8%" y="-8%" width="116%" height="122%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <style>{BASE_CSS}
  {extra_css}
    </style>
  </defs>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" ry="18" style="fill: var(--bg); stroke: var(--line); stroke-width: 1.3"/>
{body}
</svg>
"""


def pill_badge(x: float, y: float, w: float, h: float, label: str, tone: str, mono: bool = False) -> str:
    styles = {
        "teal": ("var(--teal-soft)", "var(--teal)", "var(--teal)"),
        "mint": ("var(--mint-soft)", "var(--mint)", "var(--mint)"),
        "caramel": ("var(--caramel-soft)", "var(--caramel)", "var(--caramel)"),
        "bad": ("var(--bad-soft)", "var(--bad)", "var(--bad)"),
        "muted": ("var(--faint)", "var(--line)", "var(--muted)"),
    }[tone]
    cls = ' class="mono"' if mono else ""
    r = h / 2.0
    return (
        f'  <g>\n'
        f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" ry="{r:.1f}" '
        f'style="fill: {styles[0]}; stroke: {styles[1]}; stroke-width: 1.1"/>\n'
        f'    <text x="{x + w / 2:.1f}" y="{y + h / 2 + 4.2:.1f}" text-anchor="middle"{cls} '
        f'style="font-size: 11.5px; font-weight: 700; fill: {styles[2]}">{esc(label)}</text>\n'
        f'  </g>'
    )


def node_box(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    tone: str = "teal",
    cls: str = "",
    mono: bool = False,
    rx: float = 12.0,
    font_size: float = 14.5,
) -> str:
    palettes = {
        "agent": ("var(--agent-bg)", "var(--agent-stroke)", "var(--text)", "1.5"),
        "teal": ("var(--card)", "var(--teal)", "var(--text)", "1.65"),
        "teal-fill": ("var(--teal-soft)", "var(--teal)", "var(--teal)", "1.7"),
        "mint": ("var(--mint-soft)", "var(--mint)", "var(--mint)", "1.75"),
        "caramel": ("var(--caramel-soft)", "var(--caramel)", "var(--caramel)", "1.65"),
        "bad": ("var(--bad-soft)", "var(--bad)", "var(--bad)", "1.6"),
    }
    bg, stroke, fg, sw = palettes[tone]
    g_cls = f' class="{cls}"' if cls else ""
    t_cls = ' class="mono"' if mono else ""
    return (
        f'  <g{g_cls} filter="url(#softShadow)">\n'
        f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" '
        f'style="fill: {bg}; stroke: {stroke}; stroke-width: {sw}"/>\n'
        f'    <text x="{x + w / 2:.1f}" y="{y + h / 2 + font_size * 0.35:.1f}" text-anchor="middle"{t_cls} '
        f'style="font-size: {font_size}px; font-weight: 700; fill: {fg}">{esc(label)}</text>\n'
        f'  </g>'
    )


def edge_tag(x: float, y: float, label: str, tone: str = "muted") -> str:
    colors = {
        "teal": "var(--teal)",
        "mint": "var(--mint)",
        "caramel": "var(--caramel)",
        "muted": "var(--muted)",
    }
    w = max(40.0, len(label) * 6.8 + 14.0)
    return (
        f'  <g>\n'
        f'    <rect x="{x - w / 2:.1f}" y="{y - 10:.1f}" width="{w:.1f}" height="19" rx="9.5" ry="9.5" '
        f'style="fill: var(--bg); stroke: var(--line); stroke-width: 1"/>\n'
        f'    <text x="{x:.1f}" y="{y + 3.2:.1f}" text-anchor="middle" class="mono" '
        f'style="font-size: 10.5px; font-weight: 600; fill: {colors[tone]}">{esc(label)}</text>\n'
        f'  </g>'
    )


def header_bar(title: str, subtitle: str) -> str:
    return (
        f'  <text x="32" y="39">'
        f'<tspan style="font-size: 18px; font-weight: 800; letter-spacing: -0.01em">{esc(title)}</tspan>'
        f'<tspan dx="14" class="muted" style="font-size: 13px; font-weight: 500">{esc(subtitle)}</tspan>'
        f'</text>'
    )


def build_overview() -> str:
    """Zero-crossing ZDEFC flowchart: 2 minimal agents + 11 Harness Core nodes + Joint Seal."""
    W, H = 1200, 464
    tl = Timeline(9.0, "ov")
    out: list[str] = []

    # Top header bar
    out.append(header_bar("ZDEFC Harness Architecture", "Zero-dialogue coordination through the live repository"))
    out.append(pill_badge(778, 20, 108, 26, "Chat = 0", "mint", mono=True))
    out.append(pill_badge(896, 20, 114, 26, "Lock-Free", "teal"))
    out.append(pill_badge(1020, 20, 148, 26, "0 / 215 Conflicts", "mint", mono=True))

    # ZDEFC Harness Core outer container (x=184..1028, y=64..422)
    out.append(
        '  <rect x="184" y="64" width="844" height="358" rx="16" ry="16" '
        'style="fill: var(--stage); stroke: var(--teal); stroke-width: 1.5"/>'
    )

    # 3 stage columns inside Harness Core
    stages = [
        (200, 320, "1 · WRITE GATE"),
        (534, 268, "2 · SWARM FIELD"),
        (816, 196, "3 · BARRIER SEAL"),
    ]
    for sx, sw, stitle in stages:
        out.append(
            f'  <rect x="{sx}" y="78" width="{sw}" height="330" rx="12" ry="12" '
            f'style="fill: var(--surface); stroke: var(--line); stroke-width: 1"/>'
        )
        out.append(
            f'  <text x="{sx + sw / 2:.1f}" y="101" text-anchor="middle" '
            f'style="font-size: 11.2px; font-weight: 800; letter-spacing: 0.06em; fill: var(--teal)">{esc(stitle)}</text>'
        )

    # --- Zero-Crossing Connectors ---
    # 1. Agent 1 (36..150, y=148..200) & Agent 2 (36..150, y=282..334) -> AST Parse (216..342, y=126..176)
    out.append(
        '  <path d="M 152 174 C 180 174, 184 148, 213 148" class="flow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 2" marker-end="url(#arr-teal)"/>'
    )
    out.append(
        '  <path d="M 152 308 C 186 308, 180 160, 213 160" class="flow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 2" marker-end="url(#arr-teal)"/>'
    )

    # 2. AST Parse (y=126..176) -> Child Mask (y=212..262) -> OCC Gate (y=298..348)
    out.append(
        '  <line x1="279" y1="178" x2="279" y2="209" class="flow" '
        'style="stroke: var(--teal); stroke-width: 2" marker-end="url(#arr-teal)"/>'
    )
    out.append(
        '  <line x1="279" y1="264" x2="279" y2="295" class="flow" '
        'style="stroke: var(--teal); stroke-width: 2" marker-end="url(#arr-teal)"/>'
    )

    # 3. OCC Gate (216..342, y=298..348) branches to Sibling Splice (376..504, y=212..262) & Refresh Hint (376..504, y=316..366)
    out.append(
        '  <path d="M 344 314 C 360 314, 356 237, 373 237" class="flow" '
        'style="fill: none; stroke: var(--mint); stroke-width: 2.1" marker-end="url(#arr-mint)"/>'
    )
    out.append(
        '  <path d="M 344 332 C 358 332, 358 341, 373 341" class="flow-slow" '
        'style="fill: none; stroke: var(--caramel); stroke-width: 1.9" marker-end="url(#arr-caramel)"/>'
    )

    # Refresh Hint local retry loop -> bottom of Agent 2 (zero crossings)
    out.append(
        '  <path d="M 440 368 L 440 390 L 93 390 L 93 337" class="flow-slow" '
        'style="fill: none; stroke: var(--caramel); stroke-width: 1.55" marker-end="url(#arr-caramel)"/>'
    )
    out.append(edge_tag(268, 390, "retry", "caramel"))

    # 4. Sibling Splice (376..504, y=212..262) -> Repo AST (600..736, y=126..176)
    out.append(
        '  <path d="M 506 237 C 552 237, 550 151, 597 151" class="flow" '
        'style="fill: none; stroke: var(--mint); stroke-width: 2.1" marker-end="url(#arr-teal)"/>'
    )

    # 5. Repo AST -> BOFCQ (600..736, y=212..262) -> Ant 1-Hop (550..660, y=308..356) & Firefly (676..786, y=308..356)
    out.append(
        '  <line x1="668" y1="178" x2="668" y2="209" class="flow" '
        'style="stroke: var(--teal); stroke-width: 2" marker-end="url(#arr-teal)"/>'
    )
    out.append(
        '  <path d="M 644 264 C 644 286, 605 284, 605 305" class="flow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 1.85" marker-end="url(#arr-teal)"/>'
    )
    out.append(
        '  <path d="M 692 264 C 692 286, 731 284, 731 305" class="flow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 1.85" marker-end="url(#arr-teal)"/>'
    )

    # Ant 1-Hop & Firefly merge into outer-rail state cue back to Agent 1 (zero crossings!)
    out.append(
        '  <path d="M 605 358 L 605 378 L 731 378 L 731 358" '
        'style="fill: none; stroke: var(--teal); stroke-width: 1.5"/>'
    )
    out.append(
        '  <path d="M 668 378 L 668 442 L 18 442 L 18 124 L 93 124 L 93 145" class="flow-slow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 1.55" marker-end="url(#arr-teal)"/>'
    )
    out.append(edge_tag(548, 442, "state cue", "teal"))

    # 6. Repo AST (600..736, y=126..176) -> Barrier (846..982, y=148..198)
    out.append(
        '  <path d="M 738 151 C 790 151, 792 173, 843 173" class="flow" '
        'style="fill: none; stroke: var(--teal); stroke-width: 2.1" marker-end="url(#arr-teal)"/>'
    )

    # 7. Barrier -> Joint Seal (1052..1174, y=146..200) on pass
    out.append(
        '  <line x1="984" y1="173" x2="1049" y2="173" class="flow" '
        'style="stroke: var(--mint); stroke-width: 2.4" marker-end="url(#arr-mint)"/>'
    )
    out.append(edge_tag(1016, 150, "pass", "mint"))

    # 8. Barrier -> Termite (846..982, y=296..346) on fail, with clean local 1-shot arc back to Barrier (zero crossings!)
    out.append(
        '  <line x1="896" y1="200" x2="896" y2="293" class="flow-slow" '
        'style="stroke: var(--caramel); stroke-width: 1.85" marker-end="url(#arr-caramel)"/>'
    )
    out.append(edge_tag(868, 248, "fail", "caramel"))
    out.append(
        '  <path d="M 946 296 L 946 201" class="flow-slow" '
        'style="fill: none; stroke: var(--caramel); stroke-width: 1.85" marker-end="url(#arr-caramel)"/>'
    )
    out.append(edge_tag(966, 248, "1-shot", "caramel"))

    # --- 14 Crisp Single-Keyword Nodes (2 Agents + 11 Harness Core + 1 Joint Seal) ---
    p_in = tl.pulse(0.0, 1.5)
    p_w1 = tl.pulse(1.1, 2.7)
    p_w2 = tl.pulse(2.4, 4.0)
    p_hint = tl.pulse(2.7, 4.2, "1", "0.84")
    p_repo = tl.pulse(3.6, 5.4)
    p_bofcq = tl.pulse(4.4, 6.2)
    p_swarm = tl.pulse(5.2, 6.9)
    p_bar = tl.pulse(6.3, 8.0)
    p_term = tl.pulse(6.7, 8.2, "1", "0.84")
    p_seal = tl.pulse(7.4, 9.0)

    # Outer Left Periphery (Minimal: Agent 1 & Agent 2)
    out.append(node_box(36, 148, 114, 52, "Agent 1", "agent", cls=p_in, rx=14, font_size=15))
    out.append(node_box(36, 282, 114, 52, "Agent 2", "agent", cls=p_in, rx=14, font_size=15))

    # Stage 1: Write Gate (5 nodes)
    out.append(node_box(216, 126, 126, 50, "AST Parse", "teal", cls=p_w1))
    out.append(node_box(216, 212, 126, 50, "Child Mask", "teal", cls=p_w1))
    out.append(node_box(216, 298, 126, 50, "OCC Gate", "teal-fill", cls=p_w2))
    out.append(node_box(376, 212, 128, 50, "Sibling Splice", "mint", cls=p_w2, font_size=13.6))
    out.append(node_box(376, 316, 128, 50, "Refresh Hint", "caramel", cls=p_hint, font_size=13.6))

    # Stage 2: Swarm Field (4 nodes)
    out.append(node_box(600, 126, 136, 50, "Repo AST", "teal-fill", cls=p_repo, font_size=14.8))
    out.append(node_box(600, 212, 136, 50, "BOFCQ", "teal", cls=p_bofcq, mono=True, font_size=14.5))
    out.append(node_box(550, 308, 110, 48, "Ant 1-Hop", "teal", cls=p_swarm, font_size=13.6))
    out.append(node_box(676, 308, 110, 48, "Firefly", "teal", cls=p_swarm, font_size=13.6))

    # Stage 3: Barrier Seal (2 nodes) + Outer Right Outcome (1 node)
    out.append(node_box(846, 148, 136, 50, "Barrier", "teal-fill", cls=p_bar, font_size=15))
    out.append(node_box(846, 296, 136, 50, "Termite", "caramel", cls=p_term, font_size=14.5))
    out.append(node_box(1052, 146, 122, 54, "Joint Seal", "mint", cls=p_seal, rx=15, font_size=15.2))

    return svg_wrap(
        W,
        H,
        "ZDEFC harness flowchart: Agent 1 and Agent 2 commit through AST Parse, Child Mask, OCC Gate, Sibling Splice or Refresh Hint, Repo AST, BOFCQ, Ant 1-Hop, Firefly, Barrier, Termite, and Joint Seal.",
        tl.css(),
        "\n".join(out),
    )


def build_walkthrough() -> str:
    """Three side-by-side coding clash flowcards with 1-2 crisp words per node."""
    W, H = 1200, 368
    tl = Timeline(9.0, "wt")
    out: list[str] = []

    out.append(header_bar("Three Live Repository Clashes", "Resolved directly through AST slots, contract digests, and test barriers"))
    out.append(pill_badge(1004, 20, 164, 26, "101 / 101 Recovered", "mint", mono=True))

    cards = [
        {
            "x": 26,
            "title": "1 · Same File",
            "file": "tiktoken/core.py",
            "top_a": ("encode()", True),
            "top_b": ("decode_batch()", True),
            "mid": ("Child Mask", "teal-fill"),
            "bot_main": ("Sibling Splice", "mint"),
            "bot_side": ("Refresh Hint", "caramel"),
            "win": (0.0, 3.0),
        },
        {
            "x": 416,
            "title": "2 · Renamed Arg",
            "file": "export_csv.py",
            "top_a": ("delimiter", True),
            "top_b": ("caller()", True),
            "mid": ("BOFCQ + Ant", "teal-fill"),
            "bot_main": ("First-Try Sync", "mint"),
            "bot_side": ("512-tok Cap", "teal"),
            "win": (3.0, 6.0),
        },
        {
            "x": 806,
            "title": "3 · Coupled Tests",
            "file": "cart.py",
            "top_a": ("$50 Rule", False),
            "top_b": ("$10 Coupon", False),
            "mid": ("Barrier", "teal-fill"),
            "bot_main": ("Joint Seal", "mint"),
            "bot_side": ("Termite Fix", "caramel"),
            "win": (6.0, 9.0),
        },
    ]

    for c in cards:
        cx = c["x"]
        cw = 368
        t0, t1 = c["win"]
        p_top = tl.pulse(t0, t0 + 1.2)
        p_mid = tl.pulse(t0 + 0.8, t0 + 2.2)
        p_bot = tl.pulse(t0 + 1.6, t1)

        out.append(
            f'  <rect x="{cx}" y="64" width="{cw}" height="280" rx="15" ry="15" '
            f'style="fill: var(--surface); stroke: var(--line); stroke-width: 1.2"/>'
        )
        out.append(f'  <text x="{cx + 20}" y="93" style="font-size: 15px; font-weight: 800; fill: var(--teal)">{esc(c["title"])}</text>')
        out.append(
            f'  <text x="{cx + cw - 20}" y="93" text-anchor="end" class="mono muted" '
            f'style="font-size: 11.5px; font-weight: 600">{esc(c["file"])}</text>'
        )

        # Connectors inside card
        ax, bx = cx + 88, cx + 280
        mid_cx = cx + cw / 2
        out.append(
            f'  <path d="M {ax} 158 C {ax} 182, {mid_cx - 24} 178, {mid_cx - 18} 197" class="flow" '
            f'style="fill: none; stroke: var(--teal); stroke-width: 1.8" marker-end="url(#arr-teal)"/>'
        )
        out.append(
            f'  <path d="M {bx} 158 C {bx} 182, {mid_cx + 24} 178, {mid_cx + 18} 197" class="flow" '
            f'style="fill: none; stroke: var(--teal); stroke-width: 1.8" marker-end="url(#arr-teal)"/>'
        )
        out.append(
            f'  <path d="M {mid_cx - 24} 248 C {mid_cx - 24} 268, {ax} 266, {ax} 281" class="flow" '
            f'style="fill: none; stroke: var(--mint); stroke-width: 1.9" marker-end="url(#arr-mint)"/>'
        )
        out.append(
            f'  <path d="M {mid_cx + 24} 248 C {mid_cx + 24} 268, {bx} 266, {bx} 281" class="flow-slow" '
            f'style="fill: none; stroke: var(--line-strong); stroke-width: 1.6" marker-end="url(#arr-muted)"/>'
        )

        # Top 2 nodes
        out.append(node_box(cx + 20, 112, 136, 44, c["top_a"][0], "agent", cls=p_top, mono=c["top_a"][1], font_size=13.2))
        out.append(node_box(cx + 212, 112, 136, 44, c["top_b"][0], "agent", cls=p_top, mono=c["top_b"][1], font_size=13.2))

        # Middle gate node
        out.append(node_box(cx + 106, 200, 156, 46, c["mid"][0], c["mid"][1], cls=p_mid, font_size=14))

        # Bottom 2 outcome nodes
        out.append(node_box(cx + 20, 284, 146, 44, c["bot_main"][0], c["bot_main"][1], cls=p_bot, font_size=13.2))
        out.append(node_box(cx + 202, 284, 146, 44, c["bot_side"][0], c["bot_side"][1], cls=p_bot, font_size=13.2))

    return svg_wrap(
        W,
        H,
        "Three coding clashes resolved by ZDEFC: Same File sibling splice, Renamed Arg contract sync, and Coupled Tests barrier seal.",
        tl.css(),
        "\n".join(out),
    )


def build_results() -> str:
    """Clean 3-panel 935-episode benchmark summary driven by data/figure_data.json."""
    W, H = 1200, 424
    tl = Timeline(8.0, "rs")
    out: list[str] = []

    out.append(header_bar("935-Episode Benchmark Summary", "12 repositories · 3 model families · Docker verified"))
    out.append(pill_badge(866, 20, 144, 26, "40.0% StrictPass", "mint", mono=True))
    out.append(pill_badge(1020, 20, 152, 26, "1.06M tok / pass", "teal", mono=True))

    # Panel 1: CooperBench-Lite (x=26..404)
    out.append('  <rect x="26" y="64" width="378" height="336" rx="15" ry="15" style="fill: var(--surface); stroke: var(--line); stroke-width: 1.2"/>')
    out.append('  <text x="46" y="93" style="font-size: 14.5px; font-weight: 800; fill: var(--teal)">CooperBench-Lite (100 Pairs)</text>')
    out.append('  <text x="384" y="93" text-anchor="end" class="mono muted" style="font-size: 10.8px; font-weight: 600">Strict / Conf.</text>')

    summary = DATA["summary"]
    rows_lite = [
        ("Vanilla", summary["Vanilla"]["strict"], summary["Vanilla"]["conflicts"], "bad"),
        ("STORM", summary["STORM"]["strict"], summary["STORM"]["conflicts"], "bad"),
        ("ZDEFC-Base", summary["ZDEFC-Base"]["strict"], summary["ZDEFC-Base"]["conflicts"], "teal"),
        ("File-OCC", summary["File-OCC-Base"]["strict"], summary["File-OCC-Base"]["conflicts"], "teal"),
        ("ZDEFC", summary["ZDEFC"]["strict"], summary["ZDEFC"]["conflicts"], "mint"),
    ]

    for idx, (name, val, conf, tone) in enumerate(rows_lite):
        ry = 118 + idx * 52
        bar_max = 166.0
        bw = bar_max * (val / 45.0)
        fill = {"bad": "var(--line-strong)", "teal": "var(--teal)", "mint": "var(--mint)"}[tone]
        fw = "800" if name == "ZDEFC" else "600"
        fg = "var(--mint)" if name == "ZDEFC" else "var(--text)"
        out.append(f'  <text x="46" y="{ry + 16}" style="font-size: 12.8px; font-weight: {fw}; fill: {fg}">{esc(name)}</text>')
        out.append(f'  <rect x="142" y="{ry + 3}" width="{bar_max:.1f}" height="16" rx="8" ry="8" style="fill: var(--faint)"/>')
        p_cls = tl.pulse(0.4 * idx, 3.5 + 0.4 * idx, "1", "0.9")
        out.append(
            f'  <rect x="142" y="{ry + 3}" width="{bw:.1f}" height="16" rx="8" ry="8" class="{p_cls}" '
            f'style="fill: {fill}"/>'
        )
        out.append(
            f'  <text x="318" y="{ry + 15.5}" class="mono" style="font-size: 12px; font-weight: 700; fill: {fg}">{val}%</text>'
        )
        conf_tone = "mint" if conf == 0 else "bad"
        out.append(pill_badge(354, ry, 36, 22, str(conf), conf_tone, mono=True))

    out.append('  <text x="46" y="384" class="muted" style="font-size: 11.5px; font-weight: 600">Normal submissions: 35/100 ZDEFC vs. 32/100 File-OCC</text>')

    # Panel 2: Unseen OOD-25 + Cross-Backbone Combined-30 (x=420..768)
    out.append('  <rect x="420" y="64" width="348" height="160" rx="15" ry="15" style="fill: var(--surface); stroke: var(--line); stroke-width: 1.2"/>')
    out.append('  <text x="440" y="93" style="font-size: 14.5px; font-weight: 800; fill: var(--teal)">Unseen Holdout (OOD-25)</text>')
    ood_items = [
        ("STORM", "12%", "bad", 440),
        ("Vanilla", "28%", "agent", 548),
        ("ZDEFC", "40%", "mint", 656),
    ]
    for lbl, pct_txt, tone, ox in ood_items:
        out.append(node_box(ox, 112, 94, 46, f"{lbl} {pct_txt}", tone, font_size=12.5, rx=11))
    out.append('  <text x="440" y="184" class="muted" style="font-size: 11.5px; font-weight: 600">7-0 discordant wins vs. STORM · 0 merge conflicts</text>')

    out.append('  <rect x="420" y="240" width="348" height="160" rx="15" ry="15" style="fill: var(--surface); stroke: var(--line); stroke-width: 1.2"/>')
    out.append('  <text x="440" y="269" style="font-size: 14.5px; font-weight: 800; fill: var(--teal)">3-Vendor Combined-30</text>')
    vendors = [
        ("DeepSeek", "50.0%", 440),
        ("Gemini 3", "46.7%", 548),
        ("Claude 4.5", "43.3%", 656),
    ]
    for vlbl, vpct, vx in vendors:
        out.append(
            f'  <rect x="{vx}" y="286" width="94" height="58" rx="11" ry="11" '
            f'style="fill: var(--card); stroke: var(--teal); stroke-width: 1.3"/>'
        )
        out.append(f'  <text x="{vx + 47}" y="308" text-anchor="middle" class="muted" style="font-size: 11px; font-weight: 700">{esc(vlbl)}</text>')
        out.append(f'  <text x="{vx + 47}" y="331" text-anchor="middle" class="mono" style="font-size: 14px; font-weight: 800; fill: var(--mint)">{esc(vpct)}</text>')
    out.append('  <text x="440" y="376" class="muted" style="font-size: 11.5px; font-weight: 600">70.0% interleaved schedules · 0 conflicts on all 3</text>')

    # Panel 3: All 12 Repositories (x=784..1174)
    out.append('  <rect x="784" y="64" width="390" height="336" rx="15" ry="15" style="fill: var(--surface); stroke: var(--line); stroke-width: 1.2"/>')
    out.append('  <text x="804" y="93" style="font-size: 14.5px; font-weight: 800; fill: var(--teal)">12 Repositories (ZDEFC vs. Vanilla)</text>')

    repos = sorted(DATA["repos"], key=lambda r: (-r["n"], r["repo"]))
    for idx, r in enumerate(repos):
        ry = 114 + idx * 23
        n = r["n"]
        z = r["ZDEFC"]
        v = r["Vanilla"]
        track_w = 132.0
        zw = track_w * (z / n) if n else 0.0
        vw = track_w * (v / n) if n else 0.0
        out.append(f'  <text x="804" y="{ry + 11}" class="mono" style="font-size: 11.2px; font-weight: 600">{esc(r["repo"])}</text>')
        out.append(f'  <rect x="932" y="{ry + 2}" width="{track_w:.1f}" height="10" rx="5" ry="5" style="fill: var(--faint)"/>')
        if vw > 0:
            out.append(f'  <rect x="932" y="{ry + 2}" width="{vw:.1f}" height="10" rx="5" ry="5" style="fill: var(--line-strong); opacity: 0.55"/>')
        if zw > 0:
            out.append(f'  <rect x="932" y="{ry + 2}" width="{max(6.0, zw):.1f}" height="10" rx="5" ry="5" style="fill: var(--mint)"/>')
        out.append(
            f'  <text x="1154" y="{ry + 11}" text-anchor="end" class="mono" style="font-size: 11px">'
            f'<tspan style="font-weight: 800; fill: var(--mint)">{z}</tspan>'
            f'<tspan class="muted">/{n} ({v})</tspan></text>'
        )

    return svg_wrap(
        W,
        H,
        "935-episode ZDEFC benchmark summary across CooperBench-Lite, OOD-25, 3 commercial backbones, and all 12 repositories.",
        tl.css(),
        "\n".join(out),
    )


def build_badge(left: str, right: str, color: str, icon_svg: str) -> str:
    lw = int(len(left) * 6.8 + 28)
    rw = int(len(right) * 6.8 + 18)
    total = lw + rw
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="22" viewBox="0 0 {total} 22" role="img" aria-label="{esc(left)}: {esc(right)}">\n'
        f'  <clipPath id="r"><rect width="{total}" height="22" rx="4"/></clipPath>\n'
        f'  <g clip-path="url(#r)">\n'
        f'    <rect width="{lw}" height="22" fill="#24292f"/>\n'
        f'    <rect x="{lw}" width="{rw}" height="22" fill="{color}"/>\n'
        f'  </g>\n'
        f'  <g transform="translate(7, 4)">{icon_svg}</g>\n'
        f'  <g fill="#ffffff" font-family="\'Plus Jakarta Sans\', -apple-system, BlinkMacSystemFont, sans-serif" font-size="11" font-weight="600">\n'
        f'    <text x="{23 + (lw - 23) / 2:.1f}" y="15" text-anchor="middle">{esc(left)}</text>\n'
        f'    <text x="{lw + rw / 2:.1f}" y="15" text-anchor="middle">{esc(right)}</text>\n'
        f'  </g>\n'
        f'</svg>\n'
    )


def main() -> None:
    assets_dir = ROOT / "assets"
    docs_assets = ROOT / "docs" / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    docs_assets.mkdir(parents=True, exist_ok=True)

    ov = build_overview()
    (assets_dir / "overview.svg").write_text(ov, encoding="utf-8")
    shutil.copy2(assets_dir / "overview.svg", docs_assets / "overview.svg")

    (assets_dir / "walkthrough.svg").write_text(build_walkthrough(), encoding="utf-8")
    (assets_dir / "results_frontier.svg").write_text(build_results(), encoding="utf-8")

    ico_doc = '<path d="M3 1h6l3 3v9H3z" fill="none" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/><path d="M9 1v3h3M5 7h5M5 10h5" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round"/>'
    ico_web = '<circle cx="7" cy="7" r="5.8" fill="none" stroke="#fff" stroke-width="1.3"/><ellipse cx="7" cy="7" rx="2.6" ry="5.8" fill="none" stroke="#fff" stroke-width="1.2"/><line x1="1.4" y1="7" x2="12.6" y2="7" stroke="#fff" stroke-width="1.2"/>'
    ico_play = '<polygon points="4,2.5 11.5,7 4,11.5" fill="#fff"/>'
    ico_box = '<path d="M7 1.2L12.5 4v6L7 12.8 1.5 10V4z" fill="none" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/><path d="M1.5 4L7 6.8 12.5 4M7 6.8v6" fill="none" stroke="#fff" stroke-width="1.2"/>'

    badges = {
        "badge_paper.svg": ("Paper", "PDF (22 pp.)", "#b31b1b", ico_doc),
        "badge_website.svg": ("Website", "Interactive Cinema", "#0e7490", ico_web),
        "badge_film1.svg": ("Film 1", "The Idea (4:29)", "#a64b2a", ico_play),
        "badge_film2.svg": ("Film 2", "The Proof (4:17)", "#137333", ico_play),
        "badge_docker.svg": ("Artifact", "Docker + CLI", "#2496ed", ico_box),
    }
    for fname, (l_txt, r_txt, col, ico) in badges.items():
        (assets_dir / fname).write_text(build_badge(l_txt, r_txt, col, ico), encoding="utf-8")

    print("[OK] Generated embedded-font overview.svg, walkthrough.svg, results_frontier.svg, and 5 vector badges")


if __name__ == "__main__":
    main()
