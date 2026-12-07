#!/usr/bin/env python3
"""Generate a weekly contribution line chart (SVG) from the GitHub contribution calendar.

Env: GITHUB_TOKEN, USERNAME (real run) | run with --demo for synthetic data (local test).
Output: OUT env var (default profile-3d-contrib/activity-graph.svg).
"""
import json
import os
import random
import sys
import urllib.request

OUT = os.environ.get("OUT", "profile-3d-contrib/activity-graph.svg")
W, H = 1280, 340
L, R, T, B = 64, 28, 84, 52
BG, LINE, FG, MUTED, GRID = "#020617", "#22d3ee", "#e2e8f0", "#94a3b8", "#1e293b"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch_weeks():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": os.environ["USERNAME"]}}).encode(),
        headers={
            "Authorization": "bearer " + os.environ["GITHUB_TOKEN"],
            "Content-Type": "application/json",
            "User-Agent": "profile-activity-graph",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [
        (w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"]))
        for w in weeks
        if len(w["contributionDays"]) == 7  # skip the current, still-incomplete week
    ]


def demo_weeks():
    random.seed(7)
    out = []
    for i in range(53):
        month = (i * 12) // 53 + 1
        out.append((f"2026-{month:02d}-{(i % 4) * 7 + 1:02d}", random.choice([0, 0, 0, 2, 5]) + (i // 5) ** 2))
    return out


def nice_step(maxv):
    for step in (5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000):
        if step * 4 >= maxv:
            return step
    return 5000


def render(weeks):
    values = [v for _, v in weeks]
    total = sum(values)
    step = nice_step(max(values) if values else 0)
    top = step * 4
    n = len(weeks)
    plot_w, plot_h = W - L - R, H - T - B

    def x(i):
        return L + (plot_w * i / (n - 1) if n > 1 else 0)

    def y(v):
        return T + plot_h - plot_h * v / top

    pts = [(x(i), y(v)) for i, v in enumerate(values)]
    line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area = f"M{pts[0][0]:.1f},{T + plot_h} L" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + f" L{pts[-1][0]:.1f},{T + plot_h} Z"

    grid = []
    for k in range(5):
        gy = T + plot_h - plot_h * k / 4
        grid.append(f'<line x1="{L}" y1="{gy:.1f}" x2="{W - R}" y2="{gy:.1f}" stroke="{GRID}" stroke-width="1"/>')
        grid.append(f'<text x="{L - 10}" y="{gy + 4:.1f}" text-anchor="end" fill="{MUTED}" font-size="12">{step * k}</text>')

    labels, prev = [], None
    for i, (date, _) in enumerate(weeks):
        month = int(date[5:7])
        if month != prev:
            labels.append(f'<text x="{x(i):.1f}" y="{H - 22}" text-anchor="middle" fill="{MUTED}" font-size="12">{MONTHS[month - 1]}</text>')
            prev = month

    best = max(range(n), key=lambda i: values[i]) if n else 0
    peak = (
        f'<circle cx="{pts[best][0]:.1f}" cy="{pts[best][1]:.1f}" r="4.5" fill="{LINE}"/>'
        f'<text x="{pts[best][0]:.1f}" y="{pts[best][1] - 12:.1f}" text-anchor="middle" fill="{FG}" font-size="12" font-weight="600">{values[best]}</text>'
        if n
        else ""
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="Weekly contributions over the last 12 months">
  <defs>
    <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{LINE}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{LINE}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <text x="{L}" y="40" fill="{FG}" font-size="20" font-weight="600">Weekly activity</text>
  <text x="{L}" y="62" fill="{MUTED}" font-size="13">Last 12 months · {total} contributions</text>
  {''.join(grid)}
  <path d="{area}" fill="url(#fill)"/>
  <polyline points="{line}" fill="none" stroke="{LINE}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  {peak}
  {''.join(labels)}
</svg>
"""


def main():
    weeks = demo_weeks() if "--demo" in sys.argv else fetch_weeks()
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(render(weeks))
    print(f"wrote {OUT} ({len(weeks)} weeks)")


if __name__ == "__main__":
    main()
