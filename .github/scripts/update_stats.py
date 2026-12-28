#!/usr/bin/env python3
"""Standalone stdlib script: fetches live GitHub GraphQL contributions, commits,
repos & language mix, then regenerates stats-{dark,light}.svg and snake-{dark,light}.svg."""

import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

USERNAME = os.environ.get("GH_USER", "sriram-codezz")
TOKEN = os.environ["GH_TOKEN"]
ASSETS = Path("assets")

MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": {
        "card": "#130f22", "border": "#462d6e", "border_soft": "#2d1f47",
        "text": "#f5f3ff", "text_body": "#d0c8ea", "muted": "#a195c2",
        "accent": "#c084fc", "accent_strong": "#a855f7", "warm": "#fb923c", "gold": "#fde047",
        "bar_bg": "#211838", "bar_cols": ["#c084fc", "#fb923c", "#fde047", "#7c6fa0"],
        "snake": ["#19142b", "#3d1f60", "#6d28d9", "#a855f7", "#fb923c"],
        "snake_head": "#fde047", "snake_body": "#e879f9", "snake_tail": "#fb923c", "snake_stroke": "#0b0815",
    },
    "light": {
        "card": "#fbf9ff", "border": "#cbb6f2", "border_soft": "#dfd3f8",
        "text": "#1f1435", "text_body": "#3d2d5c", "muted": "#675785",
        "accent": "#7c3aed", "accent_strong": "#6d28d9", "warm": "#ea580c", "gold": "#d97706",
        "bar_bg": "#e7def8", "bar_cols": ["#7c3aed", "#ea580c", "#d97706", "#8b7da8"],
        "snake": ["#ece6f8", "#d8b4fe", "#a78bfa", "#7c3aed", "#ea580c"],
        "snake_head": "#f59e0b", "snake_body": "#7c3aed", "snake_tail": "#ea580c", "snake_stroke": "#ffffff",
    },
}

QUERY = f"""
{{
  user(login: "{USERNAME}") {{
    contributionsCollection {{
      contributionCalendar {{
        totalContributions
        weeks {{ contributionDays {{ contributionCount date }} }}
      }}
      totalCommitContributions
    }}
    repositories(first: 50, ownerAffiliations: OWNER) {{
      totalCount
      nodes {{
        languages(first: 10, orderBy: {{field: SIZE, direction: DESC}}) {{
          edges {{ size node {{ name }} }}
        }}
      }}
    }}
  }}
}}
"""


def fetch_data():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode("utf-8"),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json", "User-Agent": "profile-stats-updater"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    user = payload["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks_raw = cal["weeks"][-26:]
    last_weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in weeks_raw]
    peak = max((d["contributionCount"] for w in weeks_raw for d in w["contributionDays"]), default=0)

    lang_map = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            n = edge["node"]["name"]
            lang_map[n] = lang_map.get(n, 0) + edge["size"]
    ordered = sorted(lang_map.items(), key=lambda kv: -kv[1])
    top3 = ordered[:3]
    other = sum(v for _, v in ordered[3:])
    lang_bytes = [[k, v] for k, v in top3] + ([["Other", other]] if other else [])

    return {
        "totalContributions": cal["totalContributions"],
        "totalCommits": user["contributionsCollection"]["totalCommitContributions"],
        "totalRepos": user["repositories"]["totalCount"],
        "peakLabel": f"{peak} contributions",
        "lastWeeks": last_weeks,
        "langBytes": lang_bytes,
    }


def render_stats(mode, data):
    t = THEMES[mode]
    px = f"st-{mode}"
    lang_bytes = data["langBytes"]
    total_b = max(1, sum(v for _, v in lang_bytes))
    raw = [v / total_b * 100 for _, v in lang_bytes]
    ints = [int(p) for p in raw]
    rem = 100 - sum(ints)
    for i in sorted(range(len(raw)), key=lambda i: raw[i] - ints[i], reverse=True)[:rem]:
        ints[i] += 1
    bar_w, gap = 812.0, 3.0
    usable = bar_w - gap * (len(lang_bytes) - 1)
    bx = 24.0
    bar_rects, legends = [], []
    leg_xs = [24, 240, 448, 650]
    for i, ((name, val), pct) in enumerate(zip(lang_bytes, ints)):
        w = usable * (val / total_b)
        col = t["bar_cols"][i % len(t["bar_cols"])]
        bar_rects.append(f'<rect x="{bx:.1f}" y="148" width="{w:.1f}" height="12" fill="{col}"/>')
        bx += w + gap
        lx = leg_xs[i] if i < len(leg_xs) else 24 + i * 200
        legends.append(f'<circle cx="{lx+5}" cy="179" r="4" fill="{col}" class="ldot" style="animation-delay:{i*0.35:.2f}s"/><text x="{lx+16}" y="183" fill="{t["text_body"]}" font-family="{MONO}" font-size="10.4" font-weight="700">{xml_escape(name)} <tspan fill="{col}">{pct}%</tspan></text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 206" width="860" height="206" role="img" aria-label="GitHub Stats and Codebase Mix">
  <defs>
    <linearGradient id="{px}-grad" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{t['accent_strong']}"/><stop offset="100%" stop-color="{t['warm']}"/></linearGradient>
    <linearGradient id="{px}-rim" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.88"/><stop offset="55%" stop-color="{t['border']}" stop-opacity="0.65"/><stop offset="100%" stop-color="{t['warm']}" stop-opacity="0.82"/></linearGradient>
    <radialGradient id="{px}-pulseG" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.28"/><stop offset="100%" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="{px}-barSheen" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="50%" stop-color="#fff" stop-opacity="0.38"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <clipPath id="{px}-bar"><rect x="24" y="148" width="812" height="12" rx="6"/></clipPath>
    <style>
      @keyframes ringSpin {{ from {{ stroke-dashoffset: 0; }} to {{ stroke-dashoffset: -195; }} }}
      @keyframes statGlow {{ 0%,100% {{ opacity: 0.45; transform: scale(0.92); }} 50% {{ opacity: 1; transform: scale(1.08); }} }}
      @keyframes dotBeat {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.45; }} }}
      @keyframes barSweep {{ 0%,55% {{ transform: translateX(-160px); opacity: 0; }} 68% {{ opacity: 1; }} 100% {{ transform: translateX(920px); opacity: 0; }} }}
      .ring {{ stroke-dasharray: 132 63; animation: ringSpin 5.4s linear infinite; }}
      .sglow {{ transform-box: fill-box; transform-origin: center; animation: statGlow 3.6s ease-in-out infinite; }}
      .ldot {{ animation: dotBeat 2.4s ease-in-out infinite; }}
      .bsweep {{ animation: barSweep 5.2s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="0.75" y="0.75" width="858.5" height="204.5" rx="16" fill="{t['card']}" stroke="url(#{px}-rim)" stroke-width="1.5"/>
  <line x1="286" y1="24" x2="286" y2="124" stroke="{t['border_soft']}" stroke-width="1.3"/>
  <line x1="574" y1="24" x2="574" y2="124" stroke="{t['border_soft']}" stroke-width="1.3"/>
  <circle cx="143" cy="64" r="46" fill="url(#{px}-pulseG)" class="sglow"/>
  <text x="143" y="64" text-anchor="middle" fill="{t['text']}" font-family="{SANS}" font-size="40" font-weight="900">{data['totalContributions']}</text>
  <text x="143" y="90" text-anchor="middle" fill="{t['accent']}" font-family="{MONO}" font-size="11.2" font-weight="700">Total Contributions</text>
  <text x="143" y="108" text-anchor="middle" fill="{t['muted']}" font-family="{MONO}" font-size="9.6">Auto-tracked · {data['totalRepos']} Repos</text>
  <circle cx="430" cy="66" r="31" fill="none" stroke="{t['bar_bg']}" stroke-width="5.5"/>
  <circle cx="430" cy="66" r="31" fill="none" stroke="url(#{px}-grad)" stroke-width="5.5" stroke-linecap="round" class="ring"/>
  <text x="430" y="74" text-anchor="middle" fill="{t['text']}" font-family="{SANS}" font-size="24" font-weight="900">{data['totalCommits']}</text>
  <text x="430" y="114" text-anchor="middle" fill="{t['warm']}" font-family="{MONO}" font-size="11.2" font-weight="700">Commits Shipped</text>
  <circle cx="717" cy="64" r="46" fill="url(#{px}-pulseG)" class="sglow"/>
  <text x="717" y="64" text-anchor="middle" fill="{t['text']}" font-family="{SANS}" font-size="40" font-weight="900">#1</text>
  <text x="717" y="90" text-anchor="middle" fill="{t['gold']}" font-family="{MONO}" font-size="11.2" font-weight="700">Code Galatta Overall</text>
  <text x="717" y="108" text-anchor="middle" fill="{t['muted']}" font-family="{MONO}" font-size="9.6">Programming &amp; DSA</text>
  <line x1="24" y1="132" x2="836" y2="132" stroke="{t['border_soft']}" stroke-width="1"/>
  <rect x="24" y="148" width="812" height="12" rx="6" fill="{t['bar_bg']}"/>
  <g clip-path="url(#{px}-bar)">{''.join(bar_rects)}<rect x="0" y="146" width="120" height="16" fill="url(#{px}-barSheen)" class="bsweep"/></g>
  {''.join(legends)}
</svg>"""


def render_snake(mode, data):
    t = THEMES[mode]
    px = f"sn-{mode}"
    lw = data["lastWeeks"]
    weeks, rows, cell, gap = len(lw), 7, 23, 7
    ox = (860 - (weeks * cell + (weeks - 1) * gap)) / 2
    oy = 48
    lvl = lambda c: 0 if c == 0 else 1 if c <= 2 else 2 if c <= 6 else 3 if c <= 12 else 4
    rects = []
    peak_xy = None
    peak_val = -1
    for wi, col in enumerate(lw):
        for ri in range(rows):
            cnt = col[ri] if ri < len(col) else 0
            x = ox + wi * (cell + gap)
            y = oy + ri * (cell + gap)
            rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="4" fill="{t["snake"][lvl(cnt)]}"/>')
            if cnt > peak_val:
                peak_val = cnt
                peak_xy = (x, y)
    peak_ring = (
        f'<rect x="{peak_xy[0] - 2:.1f}" y="{peak_xy[1] - 2:.1f}" width="{cell + 4}" height="{cell + 4}" rx="5" fill="none" stroke="{t["gold"]}" class="pk"/>'
        if peak_xy and peak_val > 0 else ""
    )
    pts = [
        (ox + c*(cell+gap) + cell/2, oy + r*(cell+gap) + cell/2)
        for r in (1, 3, 5)
        for c in (range(weeks) if (r//2)%2 == 0 else range(weeks-1, -1, -1))
    ]
    d_str = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    leg = "".join(f'<rect x="{710 + i*18}" y="268" width="12" height="12" rx="2.5" fill="{c}"/>' for i, c in enumerate(t["snake"]))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 298" width="860" height="298" role="img" aria-label="Animated Contribution Snake Graph">
  <defs>
    <linearGradient id="{px}-rim" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.88"/><stop offset="55%" stop-color="{t['border']}" stop-opacity="0.65"/><stop offset="100%" stop-color="{t['warm']}" stop-opacity="0.82"/></linearGradient>
    <path id="{px}-track" d="{d_str}" fill="none"/>
    <style>
      @keyframes chase {{ from {{ stroke-dashoffset: 0; }} to {{ stroke-dashoffset: -120; }} }}
      @keyframes peakPulse {{ 0%, 100% {{ opacity: 0.9; stroke-width: 2; }} 50% {{ opacity: 0.25; stroke-width: 3.5; }} }}
      @keyframes liveDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      .chase {{ stroke-dasharray: 14 26; animation: chase 4.5s linear infinite; }}
      .pk {{ animation: peakPulse 2.2s ease-in-out infinite; }}
      .ld {{ animation: liveDot 1.8s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="0.75" y="0.75" width="858.5" height="296.5" rx="16" fill="{t['card']}" stroke="url(#{px}-rim)" stroke-width="1.5"/>
  <text x="24" y="30" fill="{t['text']}" font-family="{MONO}" font-size="11" font-weight="800">CONTRIBUTION SNAKE · <tspan fill="{t['accent']}">LIVE 26-WEEK GRID</tspan></text>
  <circle cx="622" cy="26" r="3.6" fill="#4ade80" class="ld"/>
  <text x="836" y="30" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="10.2">{data['totalContributions']} contributions · synced daily</text>
  {''.join(rects)}
  {peak_ring}
  <path d="{d_str}" fill="none" stroke="{t['accent']}" stroke-opacity="0.16" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="{d_str}" fill="none" stroke="{t['warm']}" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round" class="chase"/>
  <g>
    <rect x="-10" y="-10" width="20" height="20" rx="4" fill="{t['snake_tail']}" opacity="0.55"><animateMotion dur="14s" repeatCount="indefinite" begin="-0.36s"><mpath href="#{px}-track"/></animateMotion></rect>
    <rect x="-10" y="-10" width="20" height="20" rx="4" fill="{t['snake_tail']}" opacity="0.78"><animateMotion dur="14s" repeatCount="indefinite" begin="-0.24s"><mpath href="#{px}-track"/></animateMotion></rect>
    <rect x="-10" y="-10" width="20" height="20" rx="4" fill="{t['snake_body']}" opacity="0.92"><animateMotion dur="14s" repeatCount="indefinite" begin="-0.12s"><mpath href="#{px}-track"/></animateMotion></rect>
    <rect x="-11" y="-11" width="22" height="22" rx="5" fill="{t['snake_head']}" stroke="{t['snake_stroke']}" stroke-width="2"><animateMotion dur="14s" repeatCount="indefinite"><mpath href="#{px}-track"/></animateMotion></rect>
  </g>
  <text x="42" y="278" fill="{t['muted']}" font-family="{MONO}" font-size="10">Peak day: <tspan fill="{t['warm']}" font-weight="700">{xml_escape(data['peakLabel'])}</tspan></text>
  <text x="698" y="278" text-anchor="end" fill="{t['muted']}" font-family="{MONO}" font-size="10">Less</text>
  {leg}
  <text x="808" y="278" fill="{t['muted']}" font-family="{MONO}" font-size="10">More</text>
</svg>"""


def main():
    data = fetch_data()
    for mode in ("dark", "light"):
        s_svg = render_stats(mode, data)
        sn_svg = render_snake(mode, data)
        ET.fromstring(s_svg)
        ET.fromstring(sn_svg)
        (ASSETS / f"stats-{mode}.svg").write_text(s_svg, encoding="utf-8")
        (ASSETS / f"snake-{mode}.svg").write_text(sn_svg, encoding="utf-8")
    print(f"Updated stats & snake SVGs ({data['totalContributions']} contribs, {data['totalCommits']} commits)")


if __name__ == "__main__":
    main()
