#!/usr/bin/env python3
"""Generate the pure-CSS animated SVG figures for the ZDEFC README and website.

    assets/overview.svg          (& docs/assets/overview.svg) how a ZDEFC episode works
    assets/walkthrough.svg       three real coding clashes: sibling splice, renamed arg, coupled tests
    assets/results_frontier.svg  935-episode outcomes, efficiency frontier, and 12-repository map

Uses CSS @keyframes on one shared timeline per figure (zero <script>, zero SMIL) so GitHub
renders smooth motion inside <img> tags across both light and dark themes. Palette uses
scholarly deep teal (#0E7490), warm caramel (#A64B2A), and soft mint/forest (#137333 / #E6F4EA).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "figure_data.json").read_text(encoding="utf-8"))

FONT = "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'SF Pro Rounded', 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEME = f"""
  :root {{
    --bg: #ffffff; --card: #f7f9fa; --line: #d5dde3; --text: #1c2228; --muted: #5a6672; --faint: #edf1f4;
    --grid: #eef2f5;
    --teal: #0e7490; --teal-soft: #e3f3f7;
    --caramel: #a64b2a; --caramel-soft: #fdf0ea;
    --mint: #137333; --mint-soft: #e6f4ea;
    --bad: #c5221f; --bad-soft: #fce8e6;
    --other: #94a3b8;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --bg: #0d1117; --card: #161b22; --line: #30363d; --text: #e6edf3; --muted: #9198a1; --faint: #21262d;
      --grid: #1c222b;
      --teal: #38bdf8; --teal-soft: #112a38;
      --caramel: #fb923c; --caramel-soft: #362013;
      --mint: #4ade80; --mint-soft: #122d1e;
      --bad: #f87171; --bad-soft: #3b1618;
      --other: #64748b;
    }}
  }}
  text {{ font-family: {FONT}; fill: var(--text); }}
  .mono {{ font-family: {MONO}; }}
  .muted {{ fill: var(--muted); }}
  .card {{ fill: var(--card); stroke: var(--line); stroke-width: 1.2; }}
  .line {{ stroke: var(--line); stroke-width: 1.5; fill: none; }}
  .arrow {{ stroke: var(--muted); stroke-width: 1.6; fill: none; marker-end: url(#head); }}
  @media (prefers-reduced-motion: reduce) {{
    * {{ animation: none !important; opacity: 1 !important; transform: none !important; }}
  }}
"""


class Timeline:
    """Single-clock CSS keyframe generator."""

    def __init__(self, cycle: float, prefix: str) -> None:
        self.cycle = cycle
        self.prefix = prefix
        self.rules: list[str] = []
        self.count = 0

    def pct(self, seconds: float) -> str:
        return f"{max(0.0, min(100.0, 100.0 * seconds / self.cycle)):.3f}%"

    def anim(self, frames: list[tuple[float, str]], extra: str = "") -> str:
        self.count += 1
        name = f"{self.prefix}{self.count}"
        frames = sorted(frames, key=lambda f: f[0])
        body = " ".join(f"{self.pct(t)} {{ {css} }}" for t, css in frames)
        self.rules.append(f"@keyframes {name}k {{ {body} }}")
        self.rules.append(f".{name} {{ animation: {name}k {self.cycle}s linear infinite; {extra} }}")
        return name

    def css(self) -> str:
        return "\n  ".join(self.rules)


def window(t: Timeline, start: float, end: float, on: str, off: str, fade: float = 0.22) -> list[tuple[float, str]]:
    return [
        (0.0, off),
        (max(0.0, start - 0.001), off),
        (start + fade, on),
        (end, on),
        (min(t.cycle, end + fade), off),
        (t.cycle, off),
    ]


def windows(t: Timeline, spans: list[tuple[float, float]], on: str, off: str, fade: float = 0.18) -> list[tuple[float, str]]:
    frames = [(0.0, off)]
    for start, end in spans:
        frames += [
            (max(0.0, start - 0.001), off),
            (start + fade, on),
            (end, on),
            (min(t.cycle, end + fade), off),
        ]
    return frames + [(t.cycle, off)]


def hold_from(t: Timeline, start: float, on: str, off: str, fade: float = 0.25) -> list[tuple[float, str]]:
    return [
        (0.0, off),
        (max(0.0, start - 0.001), off),
        (start + fade, on),
        (t.cycle - 0.35, on),
        (t.cycle, off),
    ]


def text_width(text: str, size: float, bold: bool = False) -> float:
    narrow, wide = set("ilj.,:;'|!()[] "), set("mwMW@%")
    units = sum(
        0.3 if c in narrow else 0.9 if c in wide else 0.68 if c.isupper() or c.isdigit() else 0.56
        for c in text
    )
    return units * size * (1.1 if bold else 1.0)


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head_marker() -> str:
    return (
        '<marker id="head" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill: var(--muted)"/></marker>'
    )


def svg_doc(width: int, height: int, title: str, css: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{esc(title)}">\n<title>{esc(title)}</title>\n<defs>{head_marker()}</defs>\n'
        f"<style>{THEME}\n  {css}\n</style>\n"
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="16" '
        f'style="fill: var(--bg); stroke: var(--line)"/>\n{body}\n</svg>\n'
    )


def header(title: str, sub: str) -> str:
    x = 24 + text_width(title, 18.5, True) + 16
    return (
        f'<text x="24" y="38" style="font-size: 18.5px; font-weight: 700">{esc(title)}</text>'
        f'<text x="{x:.0f}" y="38" class="muted" style="font-size: 13px">{esc(sub)}</text>'
    )


def check_mark(cx: float, cy: float, color: str, r: float = 9.5) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill: var({color})"/>'
        f'<path d="M{cx - r * 0.44:.1f} {cy:.1f} l{r * 0.32:.1f} {r * 0.32:.1f} l{r * 0.56:.1f} {-r * 0.64:.1f}" '
        f'style="fill: none; stroke: var(--bg); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round"/>'
    )


def cross_mark(cx: float, cy: float, color: str, r: float = 9.5) -> str:
    d = r * 0.36
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" style="fill: var({color})"/>'
        f'<path d="M{cx - d:.1f} {cy - d:.1f} L{cx + d:.1f} {cy + d:.1f} M{cx + d:.1f} {cy - d:.1f} L{cx - d:.1f} {cy + d:.1f}" '
        f'style="fill: none; stroke: var(--bg); stroke-width: 2.2; stroke-linecap: round"/>'
    )


def moving_dot(tl: Timeline, points: list[tuple[float, float]], times: list[float], color: str, r: float = 6.0) -> str:
    cycle = tl.cycle
    first, last = times[0], times[-1]

    def at(p: tuple[float, float]) -> str:
        return f"transform: translate({p[0]:.1f}px, {p[1]:.1f}px)"

    move = [(0.0, at(points[0])), (max(0.0, first - 0.002), at(points[0]))]
    move += [(t, at(p)) for t, p in zip(times, points)]
    move += [(min(cycle, last + 0.002), at(points[-1])), (cycle, at(points[-1]))]
    vis = tl.anim(
        [
            (0.0, "opacity: 0"),
            (max(0.0, first - 0.002), "opacity: 0"),
            (first + 0.06, "opacity: 1"),
            (last - 0.06, "opacity: 1"),
            (last, "opacity: 0"),
            (cycle, "opacity: 0"),
        ]
    )
    pos = tl.anim(move)
    return (
        f'<g class="{vis}"><circle r="{r}" class="{pos}" '
        f'style="fill: var({color}); stroke: var(--bg); stroke-width: 2"/></g>'
    )


# ---- 1. Overview SVG: How a ZDEFC episode works -----------------------------------------------------


def build_overview() -> str:
    W, H, T = 1000, 488, 14.0
    tl = Timeline(T, "o")
    out: list[str] = []
    under: list[str] = []

    out.append(header("How a ZDEFC episode works", "two agents edit one repository in parallel with Chat = 0 and zero pre-write locks"))

    # Top formulation bar: episode = (R, F1+F2, AST, P, B)
    sx0, sy, sh = 128, 54, 38
    seg = (976 - sx0) / 5
    out.append(f'<rect x="24" y="{sy}" width="952" height="{sh}" rx="10" class="card"/>')
    out.append(
        f'<text x="38" y="{sy + 24}" style="font-size: 14px; font-style: italic; font-family: Georgia, serif">'
        f"episode =</text>"
    )
    parts = [
        ("R", "Shared repo", "--teal"),
        ("F₁, F₂", "Paired specs", "--caramel"),
        ("T₀", "Live AST slots", "--teal"),
        ("P", "Public tests", "--mint"),
        ("Chat=0", "48K budget", "--text"),
    ]
    for i, (sym, label, col) in enumerate(parts):
        x = sx0 + seg * i
        st = 0.2 + 0.24 * i
        lit = tl.anim(window(tl, st, st + 0.9, "opacity: 1", "opacity: 0", 0.16))
        out.append(
            f'<rect x="{x + 4:.1f}" y="{sy + 5}" width="{seg - 8:.1f}" height="{sh - 10}" rx="7" class="{lit}" '
            f'style="fill: var(--faint)"/>'
        )
        if i:
            out.append(f'<path d="M{x:.1f} {sy + 8} V{sy + sh - 8}" class="line" style="stroke-width: 1"/>')
        out.append(
            f'<text x="{x + 14:.1f}" y="{sy + 24}" style="font-size: 13.5px; font-weight: 700; '
            f'font-family: Georgia, serif; fill: var({col})">{esc(sym)}</text>'
        )
        off_x = 14 + text_width(sym, 13.5, True) + 10
        out.append(f'<text x="{x + off_x:.1f}" y="{sy + 24}" style="font-size: 12.5px; font-weight: 600">{esc(label)}</text>')

    # Three main panels
    top, ph = 112, 224
    ax, aw = 24, 304       # Panel 1: Concurrent Agents
    fx, fw = 368, 304      # Panel 2: Shared-State & Swarm Field
    bx, bw = 712, 264      # Panel 3: Symmetric Barrier & Seal
    mid = 224
    lane = top + ph + 24

    def panel_box(x: float, w: float, col: str, title: str, sub: str, spans: list[tuple[float, float]]) -> None:
        halo = tl.anim(windows(tl, spans, "opacity: 1", "opacity: 0"))
        out.append(
            f'<rect x="{x - 3}" y="{top - 3}" width="{w + 6}" height="{ph + 6}" rx="16" class="{halo}" '
            f'style="fill: none; stroke: var({col}); stroke-width: 2.2; stroke-opacity: 0.32"/>'
        )
        out.append(f'<rect x="{x}" y="{top}" width="{w}" height="{ph}" rx="14" class="card"/>')
        out.append(
            f'<rect x="{x}" y="{top}" width="{w}" height="{ph}" rx="14" '
            f'style="fill: none; stroke: var({col}); stroke-opacity: 0.55; stroke-width: 1.4"/>'
        )
        out.append(f'<circle cx="{x + 18}" cy="{top + 22}" r="5" style="fill: var({col})"/>')
        out.append(f'<text x="{x + 30}" y="{top + 26}" style="font-size: 14.5px; font-weight: 700">{esc(title)}</text>')
        if sub:
            out.append(f'<text x="{x + 30}" y="{top + 43}" class="muted" style="font-size: 11.5px">{esc(sub)}</text>')

    panel_box(ax, aw, "--teal", "Concurrent Agents", "zero peer chat, zero pre-write locks", [(1.4, 4.2), (6.0, 9.2)])
    panel_box(fx, fw, "--caramel", "Repository AST Field", "AST-OCC + BOFCQ + Ant & Firefly", [(3.2, 6.2), (8.2, 10.6)])
    panel_box(bx, bw, "--mint", "Barrier & Termite Mold", "0-token wait + joint snapshot seal", [(9.8, 13.4)])

    # Panel 1 interior: Agent 1 (Teal) and Agent 2 (Caramel) parallel mini-editors
    for idx, (label, fn_txt, col, soft, y0) in enumerate(
        [
            ("Agent 1", "encode()  [slot #4a19]", "--teal", "--teal-soft", top + 56),
            ("Agent 2", "decode_batch()  [#8c02]", "--caramel", "--caramel-soft", top + 138),
        ]
    ):
        out.append(f'<rect x="{ax + 16}" y="{y0}" width="{aw - 32}" height="68" rx="9" style="fill: var(--bg); stroke: var(--line)"/>')
        out.append(f'<rect x="{ax + 24}" y="{y0 + 8}" width="62" height="18" rx="5" style="fill: var({soft})"/>')
        out.append(f'<text x="{ax + 55}" y="{y0 + 20.5}" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: var({col})">{label}</text>')
        out.append(f'<text x="{ax + 96}" y="{y0 + 21}" class="mono muted" style="font-size: 11px">{fn_txt}</text>')
        for row_i, bw_bar in enumerate([184, 136]):
            t_start = 1.6 + 0.35 * idx + 0.25 * row_i
            cls = tl.anim(
                [
                    (0.0, "transform: scaleX(0.15)"),
                    (t_start, "transform: scaleX(0.15)"),
                    (t_start + 0.5, "transform: scaleX(1)"),
                    (T - 0.4, "transform: scaleX(1)"),
                    (T, "transform: scaleX(0.15)"),
                ],
                "transform-box: fill-box; transform-origin: left center;",
            )
            out.append(
                f'<rect x="{ax + 26}" y="{y0 + 34 + 14 * row_i}" width="{bw_bar}" height="6.5" rx="3" class="{cls}" '
                f'style="fill: var({col}); opacity: 0.72"/>'
            )

    # Panel 2 interior: 3 stacked stigmergic operators
    ops = [
        ("1. Child-Masked AST-OCC", "splices siblings; ±30-line local hint on clash", "--teal", "--teal-soft", [(3.3, 5.8), (8.3, 10.2)]),
        ("2. BOFCQ Digest (≤ 512 tok)", "verified partner signatures at turn start", "--caramel", "--caramel-soft", [(4.4, 6.6)]),
        ("3. Ant 1-Hop + Firefly (K=2)", "dependency trail & live interface snippet", "--caramel", "--caramel-soft", [(4.8, 7.2)]),
    ]
    for k, (otitle, osub, col, soft, sp) in enumerate(ops):
        oy = top + 56 + k * 54
        lit = tl.anim(windows(tl, sp, "opacity: 1", "opacity: 0", 0.15))
        out.append(f'<rect x="{fx + 16}" y="{oy}" width="{fw - 32}" height="44" rx="8" style="fill: var(--bg); stroke: var(--line)"/>')
        out.append(
            f'<rect x="{fx + 16}" y="{oy}" width="{fw - 32}" height="44" rx="8" class="{lit}" '
            f'style="fill: var({soft}); stroke: var({col}); stroke-width: 1.4"/>'
        )
        out.append(f'<text x="{fx + 28}" y="{oy + 18}" style="font-size: 12.5px; font-weight: 700">{esc(otitle)}</text>')
        out.append(f'<text x="{fx + 28}" y="{oy + 34}" class="muted" style="font-size: 11px">{esc(osub)}</text>')

    ok_ast = tl.anim(windows(tl, [(3.8, 5.4), (8.8, 13.4)], "opacity: 1", "opacity: 0", 0.12))
    stale_ast = tl.anim(window(tl, 6.4, 7.8, "opacity: 1", "opacity: 0", 0.12))
    out.append(f'<g class="{ok_ast}">{check_mark(fx + fw - 26, top + 78, "--mint", 9)}</g>')
    out.append(f'<g class="{stale_ast}">{cross_mark(fx + fw - 26, top + 78, "--bad", 9)}</g>')

    # Panel 3 interior: Barrier + Termite test matrix + Joint Snapshot meter
    out.append(f'<text x="{bx + 16}" y="{top + 68}" style="font-size: 12px; font-weight: 600">Joint test suite (SHA-256 cached)</text>')
    for k in range(6):
        cx_cell = bx + 16 + k * 39
        cls = tl.anim(hold_from(tl, 10.2 + 0.14 * k, "opacity: 1", "opacity: 0.22", 0.12))
        out.append(f'<rect x="{cx_cell}" y="{top + 78}" width="32" height="22" rx="5" class="{cls}" style="fill: var(--mint)"/>')

    out.append(f'<rect x="{bx + 16}" y="{top + 114}" width="{bw - 32}" height="52" rx="8" style="fill: var(--bg); stroke: var(--line)"/>')
    out.append(f'<text x="{bx + 28}" y="{top + 134}" style="font-size: 12px; font-weight: 700">Termite Living Test Mold</text>')
    out.append(f'<text x="{bx + 28}" y="{top + 152}" class="muted" style="font-size: 11px">1-shot repair guard before sealing</text>')

    seal_cls = tl.anim(hold_from(tl, 11.2, "opacity: 1", "opacity: 0.45", 0.2))
    out.append(
        f'<g class="{seal_cls}"><rect x="{bx + 16}" y="{top + 178}" width="{bw - 32}" height="32" rx="8" '
        f'style="fill: var(--mint-soft); stroke: var(--mint); stroke-width: 1.4"/>'
        f'<text x="{bx + bw / 2}" y="{top + 198}" text-anchor="middle" class="mono" '
        f'style="font-size: 10.8px; font-weight: 700; fill: var(--mint)">Sealed Δ₁ = Δ₂ (0/215 confl.)</text></g>'
    )

    # Arrows & feedback lane
    out.append(f'<path d="M{ax + aw + 2} {mid} H{fx - 3}" class="arrow"/>')
    out.append(f'<text x="{(ax + aw + fx) / 2}" y="{mid - 8}" text-anchor="middle" class="muted" style="font-size: 11px">commit</text>')
    out.append(f'<path d="M{fx + fw + 2} {mid} H{bx - 3}" class="arrow"/>')
    out.append(f'<text x="{(fx + fw + bx) / 2}" y="{mid - 8}" text-anchor="middle" class="muted" style="font-size: 11px">submit</text>')

    fb_target = ax + aw * 0.55
    out.append(
        f'<path d="M{fx + fw * 0.5} {top + ph + 2} V{lane} H{fb_target} V{top + ph + 4}" class="arrow" '
        f'style="stroke-dasharray: 5 4"/>'
    )
    out.append(
        f'<text x="{(fx + fw * 0.5 + fb_target) / 2 + 40}" y="{lane + 16}" text-anchor="middle" class="muted" '
        f'style="font-size: 11.5px">artifact-mediated feedback: BOFCQ signature receipts, local refresh_hint, and pytest diagnostics</text>'
    )

    # Traveling dots: Commit 1 (Teal), Stale bounce + Hint (Red -> Caramel), Commit 3 -> Seal (Caramel -> Mint)
    under.append(moving_dot(tl, [(ax + aw - 20, mid), (fx + 40, mid)], [2.8, 3.5], "--teal"))
    under.append(
        moving_dot(
            tl,
            [(fx + fw * 0.5, top + ph - 6), (fx + fw * 0.5, lane), (fb_target, lane), (fb_target, top + ph - 6)],
            [4.5, 4.7, 5.3, 5.5],
            "--teal",
        )
    )
    under.append(moving_dot(tl, [(ax + aw - 20, mid), (fx + 40, mid)], [5.9, 6.4], "--caramel"))
    under.append(
        moving_dot(
            tl,
            [(fx + fw * 0.5, top + ph - 6), (fx + fw * 0.5, lane), (fb_target, lane), (fb_target, top + ph - 6)],
            [6.6, 6.8, 7.4, 7.6],
            "--bad",
        )
    )
    under.append(moving_dot(tl, [(ax + aw - 20, mid), (fx + fw / 2, mid), (bx + 36, mid)], [8.0, 8.8, 10.0], "--mint"))

    # Bottom concurrent commit timeline strip (y=386..466)
    ty = 392
    out.append(f'<rect x="24" y="{ty}" width="952" height="74" rx="10" class="card"/>')
    out.append(f'<text x="40" y="{ty + 25}" style="font-size: 13px; font-weight: 700">Interleaved execution</text>')
    out.append(f'<text x="40" y="{ty + 43}" class="muted" style="font-size: 11.5px">70% interleaved schedules</text>')
    out.append(f'<text x="40" y="{ty + 59}" class="muted" style="font-size: 11.5px">40.0% StrictPass (Lite-100)</text>')

    tx0, tx1 = 236, 830
    out.append(f'<text x="{tx0 - 10}" y="{ty + 28}" text-anchor="end" class="mono" style="font-size: 11px; fill: var(--teal)">A1</text>')
    out.append(f'<text x="{tx0 - 10}" y="{ty + 54}" text-anchor="end" class="mono" style="font-size: 11px; fill: var(--caramel)">A2</text>')
    out.append(f'<line x1="{tx0}" y1="{ty + 24}" x2="{tx1}" y2="{ty + 24}" class="line"/>')
    out.append(f'<line x1="{tx0}" y1="{ty + 50}" x2="{tx1}" y2="{ty + 50}" class="line"/>')

    for frac, t_hit, col, row_y in [
        (0.16, 3.4, "--teal", ty + 24),
        (0.36, 5.2, "--caramel", ty + 50),
        (0.56, 7.8, "--teal", ty + 24),
        (0.76, 9.2, "--caramel", ty + 50),
        (0.95, 11.2, "--mint", ty + 37),
    ]:
        cx_pt = tx0 + (tx1 - tx0) * frac
        c_cls = tl.anim(hold_from(tl, t_hit, "opacity: 1", "opacity: 0.18", 0.15))
        out.append(f'<circle cx="{cx_pt:.1f}" cy="{row_y}" r="6" class="{c_cls}" style="fill: var({col})"/>')

    ph_cls = tl.anim(
        [
            (0.0, "transform: translateX(0px)"),
            (1.5, "transform: translateX(0px)"),
            (11.5, f"transform: translateX({tx1 - tx0:.1f}px)"),
            (T, f"transform: translateX({tx1 - tx0:.1f}px)"),
        ]
    )
    out.append(
        f'<line x1="{tx0}" y1="{ty + 12}" x2="{tx0}" y2="{ty + 62}" class="{ph_cls}" '
        f'style="stroke: var(--text); stroke-width: 1.5; opacity: 0.45"/>'
    )
    out.append(f'<text x="960" y="{ty + 33}" text-anchor="end" style="font-size: 13px; font-weight: 700; fill: var(--mint)">1.06M tok</text>')
    out.append(f'<text x="960" y="{ty + 51}" text-anchor="end" class="muted" style="font-size: 11px">per completed pass</text>')

    return svg_doc(
        W,
        H,
        "How a ZDEFC episode works: two concurrent coding agents coordinate through AST-OCC, BOFCQ digests, and a symmetric test-guarded barrier",
        tl.css(),
        "\n".join(under + out),
    )


# ---- 2. Walkthrough SVG: Three concrete clashes in real code ----------------------------------------


def build_walkthrough() -> str:
    W, H, T = 1000, 386, 12.0
    tl = Timeline(T, "w")
    out: list[str] = []

    out.append(header("Three real coding clashes", "how ZDEFC resolves same-file edits, cross-file signature changes, and coupled tests"))

    cards = [
        (
            "Clash 1: Same file",
            "tiktoken/core.py",
            "--teal",
            "--teal-soft",
            (0.2, 4.2),
            [
                ("Agent 1:", "def encode(self, text)", "--teal"),
                ("Agent 2:", "def decode_batch(self, batch)", "--caramel"),
                ("Chat/Lock:", "33–45 confl. or 96.7% serial", "--bad"),
                ("ZDEFC:", "Child-masked slots splice live", "--mint"),
            ],
            "101 / 101 stale writes fixed locally",
        ),
        (
            "Clash 2: Renamed parameter",
            "format.py -> export_csv.py",
            "--caramel",
            "--caramel-soft",
            (4.0, 8.2),
            [
                ("Agent 1:", "renames sep -> delimiter", "--teal"),
                ("Agent 2:", "writes caller export_csv()", "--caramel"),
                ("Chat/Lock:", "stale prose -> TypeError", "--bad"),
                ("ZDEFC:", "BOFCQ + Ant 1-hop align call", "--mint"),
            ],
            "≤ 512-token verified signature receipt",
        ),
        (
            "Clash 3: Coupled tests",
            "cart.py ($50 rule + $10 coupon)",
            "--mint",
            "--mint-soft",
            (8.0, 11.8),
            [
                ("Agent 1:", "passes $50 shipping test early", "--teal"),
                ("Agent 2:", "applies $10 coupon ($45 total)", "--caramel"),
                ("Chat/Lock:", "early exit misses $5 bug", "--bad"),
                ("ZDEFC:", "0-tok barrier + Termite 1-shot", "--mint"),
            ],
            "Identical tree Δ₁ = Δ₂, 0 / 215 conflicts",
        ),
    ]

    cw, ch, cy = 304, 292, 66
    for i, (tag, file_lbl, col, soft, span, rows, foot) in enumerate(cards):
        cx = 24 + i * (cw + 20)
        halo = tl.anim(window(tl, span[0], span[1], "opacity: 1", "opacity: 0.12", 0.25))
        out.append(
            f'<rect x="{cx - 3}" y="{cy - 3}" width="{cw + 6}" height="{ch + 6}" rx="16" class="{halo}" '
            f'style="fill: none; stroke: var({col}); stroke-width: 2.2; stroke-opacity: 0.4"/>'
        )
        out.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" class="card"/>')
        out.append(f'<rect x="{cx + 16}" y="{cy + 16}" width="{cw - 32}" height="28" rx="7" style="fill: var({soft})"/>')
        out.append(
            f'<text x="{cx + 28}" y="{cy + 34.5}" style="font-size: 12.5px; font-weight: 700; fill: var({col})">'
            f"{esc(tag)}</text>"
        )
        out.append(f'<text x="{cx + 18}" y="{cy + 66}" class="mono muted" style="font-size: 11.5px">{esc(file_lbl)}</text>')

        for r_idx, (k_lbl, v_lbl, r_col) in enumerate(rows):
            ry = cy + 84 + r_idx * 40
            is_last = r_idx == 3
            bg_fill = "var(--mint-soft)" if is_last else "var(--bg)"
            stroke_c = "var(--mint)" if is_last else "var(--line)"
            out.append(
                f'<rect x="{cx + 16}" y="{ry}" width="{cw - 32}" height="32" rx="7" '
                f'style="fill: {bg_fill}; stroke: {stroke_c}; stroke-width: 1.1"/>'
            )
            out.append(
                f'<text x="{cx + 25}" y="{ry + 20}" style="font-size: 10.8px; font-weight: 700; fill: var({r_col})">'
                f"{esc(k_lbl)}</text>"
            )
            out.append(f'<text x="{cx + 96}" y="{ry + 20}" class="mono" style="font-size: 10.1px">{esc(v_lbl)}</text>')

        out.append(check_mark(cx + 26, cy + ch - 21, "--mint", 8))
        out.append(
            f'<text x="{cx + 42}" y="{cy + ch - 17}" style="font-size: 11.5px; font-weight: 600; fill: var(--mint)">'
            f"{esc(foot)}</text>"
        )

    return svg_doc(
        W,
        H,
        "Three concrete coding clashes resolved by ZDEFC: same-file AST splicing, cross-file BOFCQ + Ant alignment, and symmetric barrier with Termite guard",
        tl.css(),
        "\n".join(out),
    )


# ---- 3. Results Frontier SVG: 935-episode outcomes & 12-repository map ------------------------------


def build_results() -> str:
    W, H, T = 1000, 444, 14.0
    tl = Timeline(T, "r")
    out: list[str] = []

    out.append(header("935 episodes across 12 repositories", "CooperBench-Lite outcomes, unseen OOD-25 holdout, and per-repository resolution"))

    # Left-top panel: CooperBench-Lite (n=100 pairs)
    lx, ly, lw, lh = 24, 58, 464, 214
    out.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" class="card"/>')
    out.append(f'<text x="{lx + 18}" y="{ly + 25}" style="font-size: 14px; font-weight: 700">Official CooperBench-Lite (100 pairs)</text>')
    out.append(f'<text x="{lx + 18}" y="{ly + 42}" class="muted" style="font-size: 11.5px">StrictPass (%) and post-barrier merge conflicts</text>')

    harnesses = [
        ("Vanilla Coop", 19, "33 confl", "--other", "--bad"),
        ("STORM", 23, "45 confl", "--other", "--bad"),
        ("ZDEFC-Base", 36, "0 confl", "--teal", "--mint"),
        ("File-OCC-Base", 40, "0 confl", "--teal", "--mint"),
        ("ZDEFC (Full)", 40, "0 confl, 35 sub", "--mint", "--mint"),
    ]
    bx0, bmax_w = lx + 124, 158  # 50% -> 158px
    for i, (name, val, note, bar_c, note_c) in enumerate(harnesses):
        ry = ly + 62 + i * 29
        is_full = i == 4
        if is_full:
            out.append(f'<rect x="{lx + 10}" y="{ry - 6}" width="{lw - 20}" height="26" rx="6" style="fill: var(--mint-soft)"/>')
        fw_bar = bmax_w * (val / 50.0)
        cls = tl.anim(
            [
                (0.0, "transform: scaleX(0.08)"),
                (0.2 + 0.12 * i, "transform: scaleX(0.08)"),
                (0.9 + 0.12 * i, "transform: scaleX(1)"),
                (T - 0.4, "transform: scaleX(1)"),
                (T, "transform: scaleX(0.08)"),
            ],
            "transform-box: fill-box; transform-origin: left center;",
        )
        weight = "700" if is_full else "600"
        out.append(f'<text x="{lx + 18}" y="{ry + 11}" style="font-size: 11.8px; font-weight: {weight}">{esc(name)}</text>')
        out.append(f'<rect x="{bx0}" y="{ry}" width="{bmax_w}" height="14" rx="4" style="fill: var(--faint)"/>')
        out.append(f'<rect x="{bx0}" y="{ry}" width="{fw_bar:.1f}" height="14" rx="4" class="{cls}" style="fill: var({bar_c})"/>')
        out.append(
            f'<text x="{lx + lw - 16}" y="{ry + 11}" text-anchor="end" class="mono" style="font-size: 10.6px; font-weight: 700">'
            f'{val}.0% <tspan style="fill: var({note_c}); font-weight: 600">({esc(note)})</tspan></text>'
        )

    # Left-bottom panel: OOD-25 & Token Efficiency
    by_bot, bh_bot = 286, 134
    out.append(f'<rect x="{lx}" y="{by_bot}" width="{lw}" height="{bh_bot}" rx="14" class="card"/>')
    out.append(f'<text x="{lx + 18}" y="{by_bot + 24}" style="font-size: 13.5px; font-weight: 700">Unseen OOD-25 holdout &amp; token efficiency</text>')

    ood_rows = [
        ("OOD-25: STORM", 12.0, 50.0, "3/25 (15 confl)", "--other"),
        ("OOD-25: Vanilla", 28.0, 50.0, "7/25 (5 confl)", "--caramel"),
        ("OOD-25: ZDEFC", 40.0, 50.0, "10/25 (0 confl, p=.016)", "--mint"),
    ]
    for i, (lbl, v, vmax, txt, col) in enumerate(ood_rows):
        ry = by_bot + 40 + i * 24
        w_bar = 142 * (v / vmax)
        cls = tl.anim(
            [
                (0.0, "transform: scaleX(0.1)"),
                (0.8 + 0.15 * i, "transform: scaleX(1)"),
                (T - 0.4, "transform: scaleX(1)"),
                (T, "transform: scaleX(0.1)"),
            ],
            "transform-box: fill-box; transform-origin: left center;",
        )
        out.append(f'<text x="{lx + 18}" y="{ry + 10}" style="font-size: 11.2px; font-weight: 600">{esc(lbl)}</text>')
        out.append(f'<rect x="{lx + 124}" y="{ry}" width="142" height="12" rx="3.5" style="fill: var(--faint)"/>')
        out.append(f'<rect x="{lx + 124}" y="{ry}" width="{w_bar:.1f}" height="12" rx="3.5" class="{cls}" style="fill: var({col})"/>')
        out.append(f'<text x="{lx + lw - 16}" y="{ry + 10}" text-anchor="end" class="mono" style="font-size: 10.4px; font-weight: 600">{esc(txt)}</text>')

    out.append(
        f'<text x="{lx + 18}" y="{by_bot + 122}" class="muted" style="font-size: 11.2px">'
        f'Cost per completed pass: <tspan style="font-weight: 700; fill: var(--mint)">1.06M ZDEFC</tspan> vs. 1.71M STORM and 2.26M Vanilla</text>'
    )

    # Right panel: All 12 Repositories from data/figure_data.json
    rx, ry0, rw, rh = 508, 58, 468, 362
    out.append(f'<rect x="{rx}" y="{ry0}" width="{rw}" height="{rh}" rx="14" class="card"/>')
    out.append(f'<text x="{rx + 18}" y="{ry0 + 25}" style="font-size: 14px; font-weight: 700">Per-repository StrictPass across all 12 codebases</text>')
    out.append(
        f'<path d="M{rx + 18} {ry0 + 39} h14" style="stroke: var(--mint); stroke-width: 4; stroke-linecap: round"/>'
        f'<text x="{rx + 38}" y="{ry0 + 43}" style="font-size: 11px">ZDEFC (40/100)</text>'
        f'<path d="M{rx + 148} {ry0 + 39} h14" style="stroke: var(--other); stroke-width: 4; stroke-linecap: round"/>'
        f'<text x="{rx + 168}" y="{ry0 + 43}" class="muted" style="font-size: 11px">Vanilla Coop (19/100)</text>'
    )

    repos = DATA["repos"]
    bar_x0, bar_w = rx + 134, 218
    for idx, r in enumerate(repos):
        y = ry0 + 58 + idx * 24.5
        n = r["n"]
        z_pct = r["ZDEFC"] / n
        v_pct = r["Vanilla"] / n
        zw = max(2.0, bar_w * z_pct) if r["ZDEFC"] > 0 else 0.0
        vw = max(2.0, bar_w * v_pct) if r["Vanilla"] > 0 else 0.0
        out.append(f'<text x="{rx + 18}" y="{y + 11}" class="mono" style="font-size: 11px; font-weight: 600">{esc(r["repo"])}</text>')
        out.append(f'<rect x="{bar_x0}" y="{y}" width="{bar_w}" height="13" rx="3.5" style="fill: var(--faint)"/>')
        if vw > 0:
            out.append(f'<rect x="{bar_x0}" y="{y + 7}" width="{vw:.1f}" height="6" rx="2" style="fill: var(--other)"/>')
        if zw > 0:
            cls = tl.anim(
                [
                    (0.0, "transform: scaleX(0.08)"),
                    (0.6 + 0.1 * idx, "transform: scaleX(1)"),
                    (T - 0.4, "transform: scaleX(1)"),
                    (T, "transform: scaleX(0.08)"),
                ],
                "transform-box: fill-box; transform-origin: left center;",
            )
            out.append(f'<rect x="{bar_x0}" y="{y}" width="{zw:.1f}" height="7" rx="2" class="{cls}" style="fill: var(--mint)"/>')
        out.append(
            f'<text x="{rx + rw - 16}" y="{y + 10.5}" text-anchor="end" class="mono" style="font-size: 10.8px">'
            f'<tspan style="font-weight: 700; fill: var(--mint)">{r["ZDEFC"]}</tspan>'
            f'<tspan class="muted">/{n} (vs {r["Vanilla"]})</tspan></text>'
        )

    return svg_doc(
        W,
        H,
        "935-episode ZDEFC benchmark results across CooperBench-Lite, unseen OOD-25, and all 12 open-source repositories",
        tl.css(),
        "\n".join(out),
    )


def build_badge(left: str, right: str, color: str, icon_svg: str) -> str:
    lw = int(text_width(left, 11, True) + 28)
    rw = int(text_width(right, 11, True) + 18)
    total = lw + rw
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="22" viewBox="0 0 {total} 22" role="img" aria-label="{esc(left)}: {esc(right)}">\n'
        f'  <clipPath id="r"><rect width="{total}" height="22" rx="4"/></clipPath>\n'
        f'  <g clip-path="url(#r)">\n'
        f'    <rect width="{lw}" height="22" fill="#24292f"/>\n'
        f'    <rect x="{lw}" width="{rw}" height="22" fill="{color}"/>\n'
        f'  </g>\n'
        f'  <g transform="translate(7, 4)">{icon_svg}</g>\n'
        f'  <g fill="#ffffff" font-family="{FONT}" font-size="11" font-weight="600">\n'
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

    print("[OK] Generated overview.svg (synced to docs/assets/), walkthrough.svg, results_frontier.svg, and 5 vector badges")


if __name__ == "__main__":
    main()
