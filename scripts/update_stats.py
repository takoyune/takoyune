"""Update assets/stats-dark.svg and assets/stats-light.svg from GitHub GraphQL API."""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USER", "takoyune")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        forkCount
        releases { totalCount }
        languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name }
          }
        }
      }
    }
    contributionsCollection {
      contributionCalendar { totalContributions }
    }
  }
}
"""

LANG_COLORS_DARK = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "C#": "#178600",
    "Java": "#b07219",
    "TypeScript": "#3178c6",
    "Kotlin": "#A97BFF",
    "Other": "#6e7681",
}

LANG_COLORS_LIGHT = {
    "Python": "#3572A5",
    "JavaScript": "#e3c63f",
    "C#": "#178600",
    "Java": "#b07219",
    "TypeScript": "#3178c6",
    "Kotlin": "#8957e5",
    "Other": "#8c959f",
}

TOP_LANGS = ["Python", "JavaScript", "C#", "Java", "TypeScript", "Kotlin"]


def fetch_stats() -> dict:
    if not TOKEN:
        raise RuntimeError("GITHUB_TOKEN environment variable is required")

    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "takoyune-profile-stats",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")

    user = data["data"]["user"]
    repos = user["repositories"]["nodes"]
    lang_bytes: dict[str, int] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    total_bytes = sum(lang_bytes.values()) or 1
    top_bytes = {lang: lang_bytes.get(lang, 0) for lang in TOP_LANGS}
    other_bytes = max(0, total_bytes - sum(top_bytes.values()))

    languages = []
    for lang in TOP_LANGS:
        pct = (top_bytes[lang] / total_bytes) * 100.0
        if pct >= 0.1:
            languages.append((lang, pct))
    other_pct = (other_bytes / total_bytes) * 100.0
    if other_pct >= 0.1:
        languages.append(("Other", other_pct))

    return {
        "contributions": user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "stars": sum(r["stargazerCount"] for r in repos),
        "releases": sum(r["releases"]["totalCount"] for r in repos),
        "repos": user["repositories"]["totalCount"],
        "forks": sum(r["forkCount"] for r in repos),
        "languages": languages,
    }


def render_svg(stats: dict, theme: str) -> str:
    if theme == "dark":
        card_fill, stroke, bar_bg = "#161b22", "#30363d", "#21262d"
        val_fill, lbl_fill = "#e6edf3", "#8b949e"
        foil_op, gloss_color, gloss_op = "0.20", "#ffffff", "0.14"
        border_op = "0.65"
        spark_color = "#ffffff"
        colors = LANG_COLORS_DARK
    else:
        card_fill, stroke, bar_bg = "#f6f8fa", "#d0d7de", "#eaeef2"
        val_fill, lbl_fill = "#1f2328", "#59636e"
        foil_op, gloss_color, gloss_op = "0.18", "#ffffff", "0.55"
        border_op = "0.55"
        spark_color = "#8250df"
        colors = LANG_COLORS_LIGHT

    bar_x = 32
    bar_w = 816
    used_w = 0
    bar_rects = []
    langs = stats["languages"]
    for i, (name, pct) in enumerate(langs):
        if i == len(langs) - 1:
            w = max(0, bar_w - used_w)
        else:
            w = max(1, round((pct / 100.0) * bar_w))
        color = colors.get(name, colors["Other"])
        bar_rects.append(
            f'    <rect x="{bar_x + used_w}" y="76" width="{w}" height="8" fill="{color}"/>'
        )
        used_w += w

    legend_items = []
    step_x = bar_w / max(len(langs), 1)
    for i, (name, pct) in enumerate(langs):
        lx = round(i * step_x)
        color = colors.get(name, colors["Other"])
        legend_items.append(
            f'    <circle cx="{lx + 4}" cy="-4" r="4" fill="{color}"/>\n'
            f'    <text x="{lx + 14}" y="0" class="legend">{name} '
            f'<tspan class="legend-val">{pct:.1f}%</tspan></text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 128" width="100%" role="img" aria-label="GitHub overview and language breakdown">
  <defs>
    <clipPath id="card-clip">
      <rect x="0.5" y="0.5" width="879" height="127" rx="10"/>
    </clipPath>
    <clipPath id="bar-clip">
      <rect x="32" y="76" width="816" height="8" rx="4"/>
    </clipPath>
    <linearGradient id="holo-foil" x1="0" y1="0" x2="1" y2="0.45">
      <stop offset="0%" stop-color="#ff7ab6" stop-opacity="0"/>
      <stop offset="22%" stop-color="#ff7ab6" stop-opacity="{foil_op}"/>
      <stop offset="40%" stop-color="#ffd966" stop-opacity="{foil_op}"/>
      <stop offset="56%" stop-color="#56f0d0" stop-opacity="{foil_op}"/>
      <stop offset="74%" stop-color="#6cb6ff" stop-opacity="{foil_op}"/>
      <stop offset="88%" stop-color="#c297ff" stop-opacity="{foil_op}"/>
      <stop offset="100%" stop-color="#c297ff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="holo-gloss" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{gloss_color}" stop-opacity="0"/>
      <stop offset="42%" stop-color="{gloss_color}" stop-opacity="{gloss_op}"/>
      <stop offset="58%" stop-color="{gloss_color}" stop-opacity="{gloss_op}"/>
      <stop offset="100%" stop-color="{gloss_color}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="holo-border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ff7ab6" stop-opacity="{border_op}"/>
      <stop offset="30%" stop-color="#ffd966" stop-opacity="{border_op}"/>
      <stop offset="60%" stop-color="#56f0d0" stop-opacity="{border_op}"/>
      <stop offset="85%" stop-color="#6cb6ff" stop-opacity="{border_op}"/>
      <stop offset="100%" stop-color="#c297ff" stop-opacity="{border_op}"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .card {{ fill: {card_fill}; stroke: {stroke}; stroke-width: 1; }}
    .holo-rim {{
      fill: none;
      stroke: url(#holo-border);
      stroke-width: 1.5;
      stroke-dasharray: 280 1720;
      stroke-dashoffset: 0;
      animation: rimTrace 6.5s linear infinite;
    }}
    .divider {{ stroke: {stroke}; stroke-width: 1; }}
    .bar-bg {{ fill: {bar_bg}; }}
    .val {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 20px;
      font-weight: 700;
      fill: {val_fill};
    }}
    .lbl {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 11px;
      fill: {lbl_fill};
    }}
    .legend {{
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 11px;
      fill: {lbl_fill};
    }}
    .legend-val {{ fill: {val_fill}; font-weight: 600; }}
    .fade {{
      opacity: 0;
      animation: fadeIn 0.55s ease-out forwards;
    }}
    .bar-anim {{
      transform-box: fill-box;
      transform-origin: left center;
      transform: scaleX(0);
      animation: growX 0.9s cubic-bezier(0.16, 1, 0.3, 1) 0.15s forwards;
    }}
    .foil-sweep {{
      animation: foilMove 5.2s ease-in-out infinite;
    }}
    .gloss-sweep {{
      animation: glossMove 5.2s ease-in-out infinite;
    }}
    .sparkle-1 {{ animation: twinkle 2.8s ease-in-out 0.2s infinite; transform-box: fill-box; transform-origin: center; }}
    .sparkle-2 {{ animation: twinkle 3.3s ease-in-out 1.4s infinite; transform-box: fill-box; transform-origin: center; }}
    .sparkle-3 {{ animation: twinkle 2.6s ease-in-out 2.1s infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes fadeIn {{ to {{ opacity: 1; }} }}
    @keyframes growX {{ to {{ transform: scaleX(1); }} }}
    @keyframes foilMove {{
      0% {{ transform: translateX(-460px) skewX(-24deg); opacity: 0; }}
      18% {{ opacity: 1; }}
      55% {{ transform: translateX(960px) skewX(-24deg); opacity: 1; }}
      72%, 100% {{ transform: translateX(960px) skewX(-24deg); opacity: 0; }}
    }}
    @keyframes glossMove {{
      0% {{ transform: translateX(-340px) skewX(-24deg); opacity: 0; }}
      22% {{ opacity: 1; }}
      52% {{ transform: translateX(1020px) skewX(-24deg); opacity: 1; }}
      68%, 100% {{ transform: translateX(1020px) skewX(-24deg); opacity: 0; }}
    }}
    @keyframes rimTrace {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: -2000; }}
    }}
    @keyframes twinkle {{
      0%, 100% {{ opacity: 0; transform: scale(0.4) rotate(0deg); }}
      50% {{ opacity: 0.85; transform: scale(1.1) rotate(25deg); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .fade {{ opacity: 1; animation: none; }}
      .bar-anim {{ transform: scaleX(1); animation: none; }}
      .foil-sweep, .gloss-sweep, .holo-rim, .sparkle-1, .sparkle-2, .sparkle-3 {{
        animation: none;
        opacity: 0;
      }}
    }}
  ]]></style>

  <rect x="0.5" y="0.5" width="879" height="127" rx="10" class="card"/>

  <!-- Holographic foil + glossy diagonal tilt sheen -->
  <g clip-path="url(#card-clip)">
    <rect class="foil-sweep" x="0" y="-20" width="420" height="170" fill="url(#holo-foil)"/>
    <rect class="gloss-sweep" x="0" y="-20" width="120" height="170" fill="url(#holo-gloss)"/>
    <!-- Subtle card sparkles -->
    <path class="sparkle-1" d="M150 22 l1.8 4.2 4.2 1.8 -4.2 1.8 -1.8 4.2 -1.8 -4.2 -4.2 -1.8 4.2 -1.8z" fill="{spark_color}"/>
    <path class="sparkle-2" d="M482 32 l1.5 3.5 3.5 1.5 -3.5 1.5 -1.5 3.5 -1.5 -3.5 -3.5 -1.5 3.5 -1.5z" fill="{spark_color}"/>
    <path class="sparkle-3" d="M826 24 l1.8 4.2 4.2 1.8 -4.2 1.8 -1.8 4.2 -1.8 -4.2 -4.2 -1.8 4.2 -1.8z" fill="{spark_color}"/>
  </g>

  <!-- Animated prismatic border trace -->
  <rect x="0.75" y="0.75" width="878.5" height="126.5" rx="10" class="holo-rim"/>

  <g class="fade">
    <text x="32" y="38" class="val">{stats["contributions"]}</text>
    <text x="32" y="56" class="lbl">CONTRIBUTIONS</text>

    <line x1="176" y1="22" x2="176" y2="58" class="divider"/>

    <text x="208" y="38" class="val">{stats["stars"]}</text>
    <text x="208" y="56" class="lbl">STARS</text>

    <line x1="336" y1="22" x2="336" y2="58" class="divider"/>

    <text x="368" y="38" class="val">{stats["releases"]}</text>
    <text x="368" y="56" class="lbl">RELEASES</text>

    <line x1="504" y1="22" x2="504" y2="58" class="divider"/>

    <text x="536" y="38" class="val">{stats["repos"]}</text>
    <text x="536" y="56" class="lbl">PUBLIC REPOS</text>

    <line x1="688" y1="22" x2="688" y2="58" class="divider"/>

    <text x="720" y="38" class="val">{stats["forks"]}</text>
    <text x="720" y="56" class="lbl">FORKS</text>
  </g>

  <rect x="32" y="76" width="816" height="8" rx="4" class="bar-bg"/>
  <g clip-path="url(#bar-clip)" class="bar-anim">
{chr(10).join(bar_rects)}
  </g>

  <g class="fade" transform="translate(32, 106)">
{chr(10).join(legend_items)}
  </g>
</svg>
"""


def main() -> int:
    stats = fetch_stats()
    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "stats-dark.svg").write_text(render_svg(stats, "dark"), encoding="utf-8")
    (assets / "stats-light.svg").write_text(render_svg(stats, "light"), encoding="utf-8")
    print(
        f"Updated stats SVGs: {stats['contributions']} contrib, {stats['stars']} stars, "
        f"{stats['releases']} releases, {stats['repos']} repos, {stats['forks']} forks"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
