"""信息收集：每种信息源一个函数，返回 Item 列表。"""
from __future__ import annotations

import hashlib
import logging
import re
import warnings
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qsl, quote_plus, urlencode, urlsplit, urlunsplit
from zoneinfo import ZoneInfo

import feedparser
import requests
from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning

warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)
log = logging.getLogger("brief")

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36 MuseDailyBrief/1.0"
)
session = requests.Session()
session.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8"})
TIMEOUT = 25


# ----------------------------------------------------------------- 数据结构
@dataclass
class Item:
    title: str
    url: str
    source: str
    snippet: str = ""
    published: datetime | None = None
    score: float = 0.0
    meta: dict = field(default_factory=dict)

    @property
    def key(self) -> str:
        return hashlib.sha1(normalize_url(self.url).encode()).hexdigest()[:16]

    @property
    def title_key(self) -> str:
        return re.sub(r"[\W_]+", "", self.title.lower())[:60]


_DROP_PARAMS = {"ref", "fbclid", "gclid", "guccounter", "cmpid", "ito", "src"}


def normalize_url(url: str) -> str:
    try:
        p = urlsplit(url.strip())
        query = [
            (k, v) for k, v in parse_qsl(p.query)
            if not k.lower().startswith("utm_") and k.lower() not in _DROP_PARAMS
        ]
        host = p.netloc.lower().removeprefix("www.")
        return urlunsplit(("https", host, p.path.rstrip("/"), urlencode(query), ""))
    except Exception:
        return url


def clean_text(raw: str | None, limit: int = 400) -> str:
    if not raw:
        return ""
    text = BeautifulSoup(raw, "html.parser").get_text(" ") if "<" in raw or "&" in raw else raw
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def _struct_dt(st) -> datetime | None:
    try:
        return datetime(*st[:6], tzinfo=timezone.utc) if st else None
    except Exception:
        return None


def _iso_dt(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        return None


def _get(url: str, **kw) -> requests.Response:
    r = session.get(url, timeout=TIMEOUT, **kw)
    r.raise_for_status()
    return r


# ----------------------------------------------------------------- 各类信息源
def fetch_rss(src: dict, ctx: dict) -> list[Item]:
    feed = feedparser.parse(_get(src["url"]).content)
    name = src.get("name") or feed.feed.get("title", "RSS")
    items = []
    for e in feed.entries[: src.get("limit", 40)]:
        title, link = clean_text(e.get("title"), 300), e.get("link", "")
        if not title or not link:
            continue
        items.append(Item(
            title=title, url=link, source=name,
            snippet=clean_text(e.get("summary") or e.get("description")),
            published=_struct_dt(e.get("published_parsed") or e.get("updated_parsed")),
        ))
    return items


def fetch_google_news(src: dict, ctx: dict) -> list[Item]:
    items, errors = [], []
    when = src.get("when", "2d")
    for q in src["queries"]:
        zh = bool(re.search(r"[\u4e00-\u9fff]", q))
        hl, gl, ceid = ("zh-CN", "CN", "CN:zh-Hans") if zh else ("en-US", "US", "US:en")
        url = (f"https://news.google.com/rss/search?q={quote_plus(f'{q} when:{when}')}"
               f"&hl={hl}&gl={gl}&ceid={ceid}")
        try:
            feed = feedparser.parse(_get(url).content)
        except Exception as exc:  # 单个关键词失败不影响其他关键词
            errors.append(f"{q}: {exc}")
            continue
        for e in feed.entries[: src.get("per_query", 10)]:
            publisher = (e.get("source") or {}).get("title") or "Google News"
            title = clean_text(e.get("title"), 300)
            if title.endswith(f" - {publisher}"):
                title = title[: -len(publisher) - 3]
            items.append(Item(
                title=title, url=e.get("link", ""), source=publisher,
                published=_struct_dt(e.get("published_parsed")), meta={"query": q},
            ))
    if errors and not items:
        raise RuntimeError("; ".join(errors))
    return items


def fetch_hackernews(src: dict, ctx: dict) -> list[Item]:
    data = _get("https://hn.algolia.com/api/v1/search",
                params={"tags": "front_page", "hitsPerPage": src.get("limit", 40)}).json()
    items = []
    for h in data.get("hits", []):
        points = h.get("points") or 0
        if points < src.get("min_points", 0) or not h.get("title"):
            continue
        discuss = f"https://news.ycombinator.com/item?id={h['objectID']}"
        items.append(Item(
            title=h["title"], url=h.get("url") or discuss, source="Hacker News",
            snippet=f"{points} points · {h.get('num_comments') or 0} comments",
            published=datetime.fromtimestamp(h.get("created_at_i", 0), timezone.utc),
            score=points, meta={"discussion": discuss},
        ))
    return items


def fetch_github_trending(src: dict, ctx: dict) -> list[Item]:
    lang = src.get("language", "")
    url = f"https://github.com/trending{'/' + lang if lang else ''}?since={src.get('since', 'daily')}"
    soup = BeautifulSoup(_get(url).text, "html.parser")
    items = []
    for row in soup.select("article.Box-row")[: src.get("limit", 25)]:
        a = row.select_one("h2 a")
        if not a:
            continue
        href = a.get("href", "").strip()
        name = re.sub(r"\s+", "", href.strip("/"))
        desc = row.select_one("p")
        plang = row.select_one('[itemprop="programmingLanguage"]')
        total = row.select_one('a[href$="/stargazers"]')
        today = row.select_one("span.d-inline-block.float-sm-right")
        today_n = int(re.sub(r"\D", "", today.get_text()) or 0) if today else 0
        parts = [clean_text(desc.get_text()) if desc else ""]
        if plang:
            parts.append(f"语言 {plang.get_text(strip=True)}")
        if total:
            parts.append(f"⭐ {total.get_text(strip=True)}（今日 +{today_n}）")
        items.append(Item(
            title=name, url=f"https://github.com/{name}", source="GitHub Trending",
            snippet=" · ".join(p for p in parts if p), score=today_n,
        ))
    if not items:
        return _github_search_fallback(src)
    return items


def _github_search_fallback(src: dict) -> list[Item]:
    since = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")
    headers = {"Accept": "application/vnd.github+json"}
    import os
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    data = _get("https://api.github.com/search/repositories", headers=headers,
                params={"q": f"created:>{since}", "sort": "stars", "order": "desc",
                        "per_page": src.get("limit", 25)}).json()
    return [Item(
        title=r["full_name"], url=r["html_url"], source="GitHub 新项目",
        snippet=f"{r.get('description') or ''} · 语言 {r.get('language') or '-'} · ⭐ {r['stargazers_count']}",
        score=r["stargazers_count"],
    ) for r in data.get("items", [])]


def fetch_hf_papers(src: dict, ctx: dict) -> list[Item]:
    data = _get("https://huggingface.co/api/daily_papers", params={"limit": src.get("limit", 30)}).json()
    items = []
    for p in data:
        paper = p.get("paper", {})
        pid = paper.get("id")
        if not pid:
            continue
        up = paper.get("upvotes", 0)
        items.append(Item(
            title=clean_text(paper.get("title") or p.get("title"), 300),
            url=f"https://arxiv.org/abs/{pid}", source="HF 每日热门论文",
            snippet=f"👍{up} · " + clean_text(paper.get("summary"), 450),
            published=_iso_dt(p.get("publishedAt")), score=up + 1000,  # 热门论文排前面
        ))
    return items


def fetch_arxiv(src: dict, ctx: dict) -> list[Item]:
    query = " OR ".join(f"cat:{c}" for c in src.get("categories", ["cs.AI"]))
    resp = _get("https://export.arxiv.org/api/query", params={
        "search_query": query, "sortBy": "submittedDate", "sortOrder": "descending",
        "max_results": src.get("limit", 50)})
    items = []
    for e in feedparser.parse(resp.content).entries:
        cat = (e.get("arxiv_primary_category") or {}).get("term", "")
        authors = ", ".join(a.get("name", "") for a in e.get("authors", [])[:3])
        items.append(Item(
            title=clean_text(e.get("title"), 300), url=e.get("id") or e.get("link", ""),
            source=f"arXiv {cat}".strip(),
            snippet=f"{authors} · " + clean_text(e.get("summary"), 450),
            published=_struct_dt(e.get("published_parsed")),
        ))
    return items


# ----------------------------------------------------------------- NBA（ESPN 公开接口）
NBA_ZH = {
    "ATL": "老鹰", "BOS": "凯尔特人", "BKN": "篮网", "CHA": "黄蜂", "CHI": "公牛", "CLE": "骑士",
    "DAL": "独行侠", "DEN": "掘金", "DET": "活塞", "GS": "勇士", "GSW": "勇士", "HOU": "火箭",
    "IND": "步行者", "LAC": "快船", "LAL": "湖人", "MEM": "灰熊", "MIA": "热火", "MIL": "雄鹿",
    "MIN": "森林狼", "NO": "鹈鹕", "NOP": "鹈鹕", "NY": "尼克斯", "NYK": "尼克斯", "OKC": "雷霆",
    "ORL": "魔术", "PHI": "76人", "PHX": "太阳", "POR": "开拓者", "SAC": "国王", "SA": "马刺",
    "SAS": "马刺", "TOR": "猛龙", "UTAH": "爵士", "UTA": "爵士", "WSH": "奇才", "WAS": "奇才",
}
ESPN_HOSTS = ("https://site.web.api.espn.com", "https://site.api.espn.com")
ESPN_PATH = "/apis/site/v2/sports/basketball/nba"


def _espn(path: str, **params) -> dict:
    last = None
    for host in ESPN_HOSTS:  # 有的网络环境会拦截其中一个域名，依次尝试
        try:
            return _get(f"{host}{ESPN_PATH}{path}", params=params or None,
                        headers={"Accept": "application/json"}).json()
        except Exception as exc:
            last = exc
    raise last


def _zh(abbr: str) -> str:
    return NBA_ZH.get(abbr.upper(), abbr)


def _standing_zh(s: str) -> str:
    m = re.match(r"(\d+)\w*\s+in\s+(\w+)\s+(Conference|Division)", s or "")
    if not m:
        return s or ""
    area = {"Western": "西部", "Eastern": "东部", "Southwest": "西南赛区", "Northwest": "西北赛区",
            "Pacific": "太平洋赛区", "Atlantic": "大西洋赛区", "Central": "中部赛区",
            "Southeast": "东南赛区"}.get(m.group(2), m.group(2))
    return f"{area}第 {m.group(1)}"


def fetch_espn_nba(src: dict, ctx: dict) -> list[Item]:
    focus = [t.upper() for t in src.get("teams", [])]
    local_tz: ZoneInfo = ctx["tz"]
    now_et = datetime.now(ZoneInfo("America/New_York"))
    focus_lines, other_scores, upcoming, seen = [], [], [], set()

    for day in (now_et - timedelta(days=1), now_et):
        data = _espn("/scoreboard", dates=day.strftime("%Y%m%d"))
        for ev in data.get("events", []):
            if ev["id"] in seen:
                continue
            seen.add(ev["id"])
            comp = ev["competitions"][0]
            side = {c["homeAway"]: c for c in comp["competitors"]}
            home, away = side["home"], side["away"]
            ha, aa = home["team"]["abbreviation"], away["team"]["abbreviation"]
            status = (comp.get("status") or ev.get("status"))["type"]
            is_focus = ha in focus or aa in focus
            score = f"{_zh(aa)} {away.get('score', '')} : {home.get('score', '')} {_zh(ha)}"
            if status.get("completed"):
                if not is_focus:
                    other_scores.append(score)
                    continue
                me = home if ha in focus else away
                result = "胜 ✅" if me.get("winner") else "负 ❌"
                leader = _top_scorer(me)
                focus_lines.append(f"已结束：{score}（{_zh(me['team']['abbreviation'])}{result}）{leader}")
            elif status.get("state") == "in":
                if is_focus:
                    focus_lines.append(f"进行中：{score}（{status.get('shortDetail', '')}）")
            elif is_focus:
                start = _iso_dt(ev.get("date"))
                when = start.astimezone(local_tz).strftime("%m-%d %H:%M") if start else ""
                upcoming.append(f"{when} {_zh(aa)} @ {_zh(ha)}")

    facts: list[str] = ctx["facts"]
    for abbr in focus:
        try:
            team = _espn(f"/teams/{abbr.lower()}").get("team", {})
            rec = next((i.get("summary") for i in team.get("record", {}).get("items", [])
                        if i.get("type") == "total"), None) or "-"
            standing = _standing_zh(team.get("standingSummary", ""))
            line = f"{_zh(abbr)}：战绩 {rec}" + (f"，{standing}" if standing else "")
            nxt = (team.get("nextEvent") or [{}])[0]
            start = _iso_dt(nxt.get("date"))
            if start and start > datetime.now(timezone.utc):
                teams = [_zh(t.strip()) for t in re.split(r"\s+(?:@|VS)\s+", nxt.get("shortName", ""))]
                line += f"；下一场 {start.astimezone(local_tz):%m-%d %H:%M} {' @ '.join(teams)}"
            facts.append(line)
        except Exception as exc:
            log.warning("ESPN team %s failed: %s", abbr, exc)
    facts.extend(focus_lines)
    if upcoming:
        facts.append("即将开赛：" + "；".join(upcoming))
    if other_scores:
        facts.append("其他比分：" + "；".join(other_scores))
    return []


def _top_scorer(competitor: dict) -> str:
    try:
        for cat in competitor.get("leaders", []):
            if cat.get("name") in ("points", "pointsPerGame"):
                top = cat["leaders"][0]
                return f"· 得分最高 {top['athlete']['displayName']} {top['displayValue']}"
    except Exception:
        pass
    return ""


# ----------------------------------------------------------------- 汇总
FETCHERS = {
    "rss": fetch_rss,
    "google_news": fetch_google_news,
    "hackernews": fetch_hackernews,
    "github_trending": fetch_github_trending,
    "hf_papers": fetch_hf_papers,
    "arxiv": fetch_arxiv,
    "espn_nba": fetch_espn_nba,
}


def collect_section(sec: dict, ctx: dict) -> tuple[list[Item], list[str], list[str]]:
    items, facts, errors = [], [], []
    now = datetime.now(timezone.utc)
    for src in sec.get("sources", []):
        label = f"{sec['title']} / {src.get('name') or src['type']}"
        fn = FETCHERS.get(src["type"])
        if not fn:
            errors.append(f"{label}: 未知的信息源类型 {src['type']}")
            continue
        try:
            got = fn(src, {**ctx, "facts": facts})
        except Exception as exc:
            log.warning("%s failed: %s", label, exc)
            errors.append(f"{label}: {exc}")
            continue
        hours = src.get("lookback_hours", sec.get("lookback_hours", ctx["lookback_hours"]))
        cutoff = now - timedelta(hours=hours)
        got = [i for i in got if i.url and (i.published is None or i.published >= cutoff)]
        log.info("%s: %d items", label, len(got))
        items.extend(got)
    return items, facts, errors
