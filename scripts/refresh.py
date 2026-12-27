#!/usr/bin/env python3
"""Render daily PillarStar open hub (MCP, True Solar Time, 2027 Ding-Wei & Classical Scriptorium)."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STEMS = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]


def day_gz(dt_u8: datetime) -> str:
    # 2000-01-01 is 戊午 (index 54 in 0-based 60 JiaZi where 甲子=0)
    base = datetime(2000, 1, 1, tzinfo=timezone(timedelta(hours=8)))
    days = (dt_u8.date() - base.date()).days
    idx = (54 + days) % 60
    return f"{STEMS[idx % 10]}{BRANCHES[idx % 12]}"


def main() -> None:
    u8 = datetime.now(timezone(timedelta(hours=8)))
    today_str = u8.strftime("%Y-%m-%d")
    gz = day_gz(u8)

    readme = f"""# PillarStar 星柱 — True Solar Time BaZi, Zi Wei Dou Shu & Open MCP Hub

> Updated `{today_str} (UTC+8)` · Today's Solar Day Pillar: **{gz}日** · Live Platform: **[pillarstar.app](https://pillarstar.app/)**

**PillarStar** builds deterministic astronomical True Solar Time Four Pillars (BaZi), Zi Wei Dou Shu (三合 / 中州 / 欽天四化), and Western Natal Astrology tools grounded in **17 pre-modern public-domain classics** — plus the open-source **`@pillarstar/bazi-mcp`** server for Claude, Cursor, and Cline.

## Live Tools & Multilingual Portals
- 🧭 **[Free True Solar Time BaZi Calculator](https://pillarstar.app/bazi-calculator)** ([繁體中文版](https://pillarstar.app/zh-tw/bazi-calculator))
- 🔌 **[`@pillarstar/bazi-mcp` MCP Server Docs](https://pillarstar.app/mcp)** — Zero-hallucination deterministic BaZi, ZiWei & 17-classics RAG for AI agents
- 🔥 **[2027 Ding-Wei Fire Goat Forecast Hub](https://pillarstar.app/2027-forecast)** ([2027 丁未年繁體總綱](https://pillarstar.app/zh-tw/2027-forecast) · [六十日柱全查](https://pillarstar.app/zh-tw/day-pillars-2027))
- 📜 **[Classical Scriptorium (17 Public-Domain Classics + 100 Terms Wiki)](https://pillarstar.app/library)** ([繁體藏經閣](https://pillarstar.app/zh-tw/library))
- 🏷️ **[Live Daily Almanac SVG Badge & Embed Showcase](https://pillarstar.app/embed)**
- 📦 **Open-Source MCP Ecosystem**: [GitHub `pillarstar/bazi-mcp`](https://github.com/pillarstar/bazi-mcp) · [npm `@pillarstar/bazi-mcp`](https://www.npmjs.com/package/@pillarstar/bazi-mcp) · [Glama Directory (Grade A)](https://glama.ai/mcp/servers/pillarstar/bazi-mcp)

![Today's PillarStar Almanac](https://pillarstar.app/api/badge/today-almanac.svg?lang=en)

## Quick MCP Install
```bash
claude mcp add pillarstar-bazi -- npx -y @pillarstar/bazi-mcp
```
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>PillarStar Open Hub — True Solar Time BaZi, 2027 Ding-Wei &amp; MCP Server</title>
  <meta name="description" content="Official PillarStar open hub for @pillarstar/bazi-mcp, True Solar Time BaZi & Zi Wei Dou Shu calculators, 17 public-domain classics, and 2027 Ding-Wei forecasts." />
  <style>
    body{{font-family:Georgia,serif;max-width:860px;margin:0 auto;padding:36px 20px;background:#faf8f3;color:#1f1a17;line-height:1.7}}
    a{{color:#8b4513;text-decoration:none;font-weight:600}} a:hover{{text-decoration:underline}}
    .card{{background:#fff;border:1px solid #e6dec8;border-radius:12px;padding:20px;margin:16px 0}}
    ul{{padding-left:20px}} li{{margin:8px 0}}
  </style>
</head>
<body>
  <h1>PillarStar 星柱 — Open Metaphysics &amp; MCP Hub</h1>
  <p>Updated {today_str} (UTC+8) · Today's Day Pillar: <strong>{gz}日</strong></p>
  <div class="card">
    <h2>Core Web Tools (EN / 繁體中文)</h2>
    <ul>
      <li><a href="https://pillarstar.app/">PillarStar Main Platform</a> · <a href="https://pillarstar.app/?lang=zh-tw">繁體中文首頁</a></li>
      <li><a href="https://pillarstar.app/bazi-calculator">Free True Solar Time BaZi Calculator</a> · <a href="https://pillarstar.app/zh-tw/bazi-calculator">免費真太陽時八字排盤</a></li>
      <li><a href="https://pillarstar.app/2027-forecast">2027 Ding-Wei (Fire Goat) Annual Forecast</a> · <a href="https://pillarstar.app/zh-tw/2027-forecast">2027 丁未流年運勢總綱</a></li>
      <li><a href="https://pillarstar.app/zh-tw/day-pillars-2027">2027 六十甲子日柱流年全集</a></li>
      <li><a href="https://pillarstar.app/library">Classical Scriptorium (17 Public-Domain Classics)</a> · <a href="https://pillarstar.app/zh-tw/library">繁體藏經閣</a></li>
    </ul>
  </div>
  <div class="card">
    <h2>For AI Developers: @pillarstar/bazi-mcp</h2>
    <p>Deterministic local BaZi, Zi Wei Dou Shu, Western Natal, and public-domain classical text search MCP server for Claude, Cursor, and Cline — verified on the Official MCP Registry (<code>app.pillarstar/bazi-mcp</code>).</p>
    <p><a href="https://pillarstar.app/mcp">Read Full MCP Documentation →</a> · <a href="https://github.com/pillarstar/bazi-mcp">GitHub Repo</a> · <a href="https://www.npmjs.com/package/@pillarstar/bazi-mcp">npm Package</a> · <a href="https://glama.ai/mcp/servers/pillarstar/bazi-mcp">Glama Listing</a> · <a href="https://pillarstar.app/embed">Live SVG Badges</a></p>
  </div>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
