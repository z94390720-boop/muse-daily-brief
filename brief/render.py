"""把简报渲染成 Markdown（给 Muse 读）、手机网页（GitHub Pages）和邮件 HTML。"""
from __future__ import annotations

import html
import json
import shutil
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path


def e(s) -> str:
    return html.escape(str(s or ""), quote=True)


def brief_title(b: dict, cfg: dict) -> str:
    return f"{cfg.get('site_title', '每日简报')} · {b['date']} {b['edition']}"


def _meta_line(row: dict) -> str:
    return " · ".join(x for x in (row.get("source"), row.get("published_local")) if x)


# =================================================================== Markdown
def to_markdown(b: dict, cfg: dict) -> str:
    tzl = cfg.get("timezone_label", "")
    out = [f"# 📰 {brief_title(b, cfg)}", "",
           f"> 生成时间：{b['generated_local']}（{tzl}） · AI 总结：{'开' if b.get('ai') else '关'}", ""]
    if b.get("highlights"):
        out += ["## ⚡ 今日要点", ""] + [f"- {h}" for h in b["highlights"]] + [""]
    for sec in b["sections"]:
        out += [f"## {sec.get('emoji', '')} {sec['title']}".strip(), ""]
        if sec.get("overview"):
            out += [f"_{sec['overview']}_", ""]
        if sec.get("facts"):
            out += [f"- 📊 {f}" for f in sec["facts"]] + [""]
        if not sec["items"]:
            out += ["（本时段暂无新内容）", ""]
        for i, row in enumerate(sec["items"], 1):
            head = row["title_zh"] or row["title"]
            out.append(f"{i}. **{head}**" + (f" —— {row['summary']}" if row.get("summary") else ""))
            orig = f"原文：{row['title']}" if row["title_zh"] else "链接"
            out.append(f"   - {orig}（{_meta_line(row)}）<{row['url']}>")
        out.append("")
    if b.get("errors"):
        out += ["---", "", f"<details><summary>有 {len(b['errors'])} 个信息源本次抓取失败</summary>", ""]
        out += [f"- {x}" for x in b["errors"]] + ["", "</details>", ""]
    return "\n".join(out)


def index_markdown(briefs: list[dict], cfg: dict) -> str:
    out = [f"# {cfg.get('site_title', '每日简报')} · 历史索引", "",
           "最新一期始终在 [latest.md](latest.md)。", ""]
    for b in briefs:
        y, m = b["date"][:4], b["date"][5:7]
        out.append(f"- [{b['date']} {b['edition']}]({y}/{m}/{b['id']}.md)")
    return "\n".join(out) + "\n"


# =================================================================== 网页
def _page(cfg: dict, title: str, body: str, rel: str = "") -> str:
    short = e(cfg.get("short_name", "简报"))
    return f"""<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="{short}">
<meta name="theme-color" content="#f6f7fb" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f1115" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">
<link rel="icon" href="{rel}icon-192.png">
<link rel="manifest" href="{rel}manifest.webmanifest">
<link rel="alternate" type="application/rss+xml" href="{rel}feed.xml">
<link rel="stylesheet" href="{rel}style.css">
<title>{e(title)}</title>
</head><body><main>
{body}
</main></body></html>
"""


def _brief_body(b: dict, cfg: dict, rel: str, prev_id=None, next_id=None) -> str:
    tzl = cfg.get("timezone_label", "")
    chips = "".join(
        f'<a href="#{e(s["id"])}">{e(s.get("emoji", ""))} {e(s["title"])}</a>' for s in b["sections"])
    h = [f"""<header>
<div class="top"><span class="brand">📰 {e(cfg.get('site_title', '每日简报'))}</span>
<a class="arch" href="{rel}archive.html">往期</a></div>
<h1>{e(b['date'])} <span class="ed">{e(b['edition'])}</span></h1>
<div class="sub">更新于 {e(b['generated_local'])}（{e(tzl)}）</div>
<nav class="chips">{chips}</nav>
</header>"""]
    if b.get("highlights"):
        lis = "".join(f"<li>{e(x)}</li>" for x in b["highlights"])
        h.append(f'<section class="card hl"><h2>⚡ 今日要点</h2><ul>{lis}</ul></section>')
    for sec in b["sections"]:
        parts = [f'<section class="card" id="{e(sec["id"])}"><h2>{e(sec.get("emoji", ""))} {e(sec["title"])}</h2>']
        if sec.get("overview"):
            parts.append(f'<p class="ov">{e(sec["overview"])}</p>')
        if sec.get("facts"):
            parts.append('<ul class="facts">' + "".join(f"<li>{e(f)}</li>" for f in sec["facts"]) + "</ul>")
        if not sec["items"]:
            parts.append('<p class="empty">本时段暂无新内容</p>')
        else:
            parts.append('<ol class="items">')
            for row in sec["items"]:
                zh = row["title_zh"] or row["title"]
                orig = f'<div class="orig">{e(row["title"])}</div>' if row["title_zh"] and row["title_zh"] != row["title"] else ""
                summ = f'<p class="sum">{e(row["summary"])}</p>' if row.get("summary") else ""
                extra = ""
                if row.get("meta", {}).get("discussion"):
                    extra = f' · <a href="{e(row["meta"]["discussion"])}" target="_blank" rel="noopener">讨论</a>'
                parts.append(
                    f'<li><a class="t" href="{e(row["url"])}" target="_blank" rel="noopener">{e(zh)}</a>'
                    f'{orig}{summ}<div class="meta">{e(_meta_line(row))}{extra}</div></li>')
            parts.append("</ol>")
        parts.append("</section>")
        h.append("".join(parts))
    nav = ['<nav class="pager">']
    nav.append(f'<a href="{rel}b/{e(prev_id)}.html">← 上一期</a>' if prev_id else "<span></span>")
    nav.append(f'<a href="{rel}archive.html">全部往期</a>')
    nav.append(f'<a href="{rel}b/{e(next_id)}.html">下一期 →</a>' if next_id else "<span></span>")
    nav.append("</nav>")
    h.append("".join(nav))
    if b.get("errors"):
        lis = "".join(f"<li>{e(x)}</li>" for x in b["errors"])
        h.append(f'<details class="err"><summary>{len(b["errors"])} 个信息源本次抓取失败</summary><ul>{lis}</ul></details>')
    h.append('<footer>由 GitHub Actions 自动生成' + (' · DeepSeek 总结' if b.get("ai") else '') + '</footer>')
    return "\n".join(h)


def build_site(briefs: list[dict], cfg: dict, out: Path, static: Path, site_url: str) -> None:
    """briefs 按时间从新到旧排列。"""
    if out.exists():
        shutil.rmtree(out)
    (out / "b").mkdir(parents=True)
    for f in static.iterdir():
        if f.is_file():
            shutil.copy2(f, out / f.name)
    (out / ".nojekyll").write_text("")

    shown = briefs[: cfg.get("site_max_briefs", 120)]
    for i, b in enumerate(shown):
        prev_id = shown[i + 1]["id"] if i + 1 < len(shown) else None
        next_id = shown[i - 1]["id"] if i > 0 else None
        (out / "b" / f"{b['id']}.html").write_text(
            _page(cfg, brief_title(b, cfg), _brief_body(b, cfg, "../", prev_id, next_id), "../"),
            encoding="utf-8")
    if shown:
        latest = shown[0]
        prev_id = shown[1]["id"] if len(shown) > 1 else None
        (out / "index.html").write_text(
            _page(cfg, brief_title(latest, cfg), _brief_body(latest, cfg, "", prev_id, None)), encoding="utf-8")
        (out / "latest.md").write_text(to_markdown(latest, cfg), encoding="utf-8")
        (out / "latest.json").write_text(json.dumps(latest, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        (out / "index.html").write_text(_page(cfg, "每日简报", "<p>还没有简报</p>"), encoding="utf-8")

    # 往期列表
    rows, last_month = [], None
    for b in shown:
        month = b["date"][:7]
        if month != last_month:
            rows.append(f"<h2>{e(month)}</h2>")
            last_month = month
        hl = e(b["highlights"][0]) if b.get("highlights") else ""
        rows.append(f'<a class="arow" href="b/{e(b["id"])}.html"><b>{e(b["date"])} {e(b["edition"])}</b>'
                    f'<span>{hl}</span></a>')
    body = (f'<header><div class="top"><span class="brand">📰 {e(cfg.get("site_title", "每日简报"))}</span>'
            f'<a class="arch" href="index.html">最新</a></div><h1>往期简报</h1></header>'
            f'<section class="card">{"".join(rows) or "暂无"}</section>')
    (out / "archive.html").write_text(_page(cfg, "往期简报", body), encoding="utf-8")

    manifest = {
        "name": cfg.get("site_title", "每日简报"), "short_name": cfg.get("short_name", "简报"),
        "start_url": "./", "scope": "./", "display": "standalone",
        "background_color": "#f6f7fb", "theme_color": "#4f46e5", "lang": "zh-CN",
        "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}],
    }
    (out / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
    (out / "feed.xml").write_text(_rss(shown[:30], cfg, site_url), encoding="utf-8")


def _rss(briefs: list[dict], cfg: dict, site_url: str) -> str:
    base = site_url.rstrip("/") + "/" if site_url else ""
    items = []
    for b in briefs:
        desc = "<br>".join(e(h) for h in b.get("highlights", [])) or e(brief_title(b, cfg))
        pub = format_datetime(datetime.fromisoformat(b["generated_at"]))
        items.append(f"<item><title>{e(brief_title(b, cfg))}</title><link>{base}b/{b['id']}.html</link>"
                     f"<guid>{base}b/{b['id']}.html</guid><pubDate>{pub}</pubDate>"
                     f"<description>{e(desc)}</description></item>")
    return ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
            f"<title>{e(cfg.get('site_title', '每日简报'))}</title><link>{base}</link>"
            f"<description>自动生成的每日信息简报</description>{''.join(items)}</channel></rss>")


# =================================================================== 邮件
def to_email_html(b: dict, cfg: dict, site_url: str) -> str:
    S = {
        "wrap": "max-width:680px;margin:0 auto;padding:16px;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Helvetica Neue',Arial,sans-serif;color:#1f2330;background:#ffffff;",
        "h1": "font-size:22px;margin:0 0 4px;",
        "sub": "color:#6b7280;font-size:13px;margin:0 0 16px;",
        "card": "border:1px solid #e5e7eb;border-radius:12px;padding:14px 16px;margin:0 0 14px;",
        "h2": "font-size:17px;margin:0 0 8px;",
        "ov": "color:#4b5563;font-size:14px;margin:0 0 10px;font-style:italic;",
        "li": "margin:0 0 12px;font-size:15px;line-height:1.5;",
        "a": "color:#4f46e5;text-decoration:none;font-weight:600;",
        "orig": "color:#6b7280;font-size:12px;",
        "meta": "color:#9ca3af;font-size:12px;",
        "fact": "font-size:14px;margin:0 0 4px;",
    }
    tzl = cfg.get("timezone_label", "")
    h = [f'<div style="{S["wrap"]}">',
         f'<h1 style="{S["h1"]}">📰 {e(brief_title(b, cfg))}</h1>',
         f'<p style="{S["sub"]}">生成于 {e(b["generated_local"])}（{e(tzl)}）'
         + (f' · <a style="color:#4f46e5" href="{e(site_url)}">在网页中查看</a>' if site_url else "") + "</p>"]
    if b.get("highlights"):
        h.append(f'<div style="{S["card"]}background:#eef2ff;"><h2 style="{S["h2"]}">⚡ 今日要点</h2><ul style="padding-left:18px;margin:0;">'
                 + "".join(f'<li style="{S["li"]}">{e(x)}</li>' for x in b["highlights"]) + "</ul></div>")
    for sec in b["sections"]:
        h.append(f'<div style="{S["card"]}"><h2 style="{S["h2"]}">{e(sec.get("emoji", ""))} {e(sec["title"])}</h2>')
        if sec.get("overview"):
            h.append(f'<p style="{S["ov"]}">{e(sec["overview"])}</p>')
        for f in sec.get("facts", []):
            h.append(f'<p style="{S["fact"]}">📊 {e(f)}</p>')
        if not sec["items"]:
            h.append(f'<p style="{S["meta"]}">本时段暂无新内容</p>')
        h.append('<ol style="padding-left:20px;margin:0;">')
        for row in sec["items"]:
            zh = row["title_zh"] or row["title"]
            h.append(f'<li style="{S["li"]}"><a style="{S["a"]}" href="{e(row["url"])}">{e(zh)}</a>')
            if row["title_zh"] and row["title_zh"] != row["title"]:
                h.append(f'<br><span style="{S["orig"]}">{e(row["title"])}</span>')
            if row.get("summary"):
                h.append(f'<br>{e(row["summary"])}')
            h.append(f'<br><span style="{S["meta"]}">{e(_meta_line(row))}</span></li>')
        h.append("</ol></div>")
    h.append(f'<p style="{S["meta"]}">由 GitHub Actions 自动生成。</p></div>')
    return "".join(h)
