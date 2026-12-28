"""调用 DeepSeek（OpenAI 兼容接口）做中文筛选与总结。没有 API Key 时自动降级为原文列表。"""
from __future__ import annotations

import json
import logging
import os
import re
import time

import requests

from .collect import Item

log = logging.getLogger("brief")

SYSTEM = (
    "你是一位严谨的中文信息编辑，负责为读者编写每日信息简报。"
    "只能依据提供的材料写作，绝不编造材料里没有的事实、日期或数字。"
    "输出必须是合法的 JSON，不要输出任何其他文字。"
)


def _extract_json(text: str) -> dict:
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start : end + 1])


class Summarizer:
    def __init__(self, cfg: dict, tz):
        ai = cfg.get("ai", {})
        self.key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("AI_API_KEY")
        self.base = (os.getenv("AI_BASE_URL") or ai.get("base_url", "https://api.deepseek.com")).rstrip("/")
        self.model = os.getenv("AI_MODEL") or ai.get("model", "deepseek-chat")
        self.profile = cfg.get("reader_profile", "").strip()
        self.tz = tz
        self.enabled = bool(self.key)
        self.errors: list[str] = []

    # ------------------------------------------------------------------
    def _chat(self, user: str, max_tokens: int = 3000) -> dict:
        last = None
        for attempt in range(3):
            try:
                r = requests.post(
                    f"{self.base}/chat/completions",
                    headers={"Authorization": f"Bearer {self.key}"},
                    json={
                        "model": self.model,
                        "messages": [{"role": "system", "content": SYSTEM},
                                     {"role": "user", "content": user}],
                        "temperature": 0.3,
                        "max_tokens": max_tokens,
                        "response_format": {"type": "json_object"},
                    },
                    timeout=180,
                )
                r.raise_for_status()
                return _extract_json(r.json()["choices"][0]["message"]["content"])
            except Exception as exc:
                last = exc
                log.warning("AI attempt %d failed: %s", attempt + 1, exc)
                time.sleep(4 * (attempt + 1))
        raise RuntimeError(f"AI 调用失败：{last}")

    # ------------------------------------------------------------------
    def pick(self, sec: dict, items: list[Item], facts: list[str]) -> dict:
        """返回 {"overview": str, "items": [{"item": Item, "title_zh": str, "summary": str}]}"""
        n = sec.get("max_items", 8)
        if not items:
            return {"overview": "", "items": []}
        if not self.enabled:
            return self._fallback(items, n)

        lines = []
        for i, it in enumerate(items):
            when = it.published.astimezone(self.tz).strftime("%m-%d %H:%M") if it.published else ""
            head = f"[{i}] ({it.source}{' · ' + when if when else ''}) {it.title}"
            lines.append(head + (f"\n    {it.snippet}" if it.snippet else ""))
        parts = [f"板块：{sec['title']}", f"读者画像：{self.profile}"]
        if sec.get("ai_hint"):
            parts.append(f"板块要求：{sec['ai_hint'].strip()}")
        if facts:
            parts.append("已知数据（来自官方数据接口，可在概述中引用）：\n" + "\n".join(facts))
        parts.append("候选条目：\n" + "\n".join(lines))
        parts.append(
            f"请从候选条目中挑出最多 {n} 条最值得这位读者看的内容：合并同一事件的重复报道，"
            f"剔除广告、软文和明显无关的条目；优质内容不足时可以少于 {n} 条。按重要性从高到低排序。\n"
            '只输出 JSON：{"overview": "用 1-2 句中文概括本板块今天最重要的动态", '
            '"items": [{"id": 候选编号, "title_zh": "简洁的中文标题", '
            '"summary": "1-2 句中文要点：发生了什么、为什么值得关注；材料中有具体日期/截止时间/数字就写出来"}]}'
        )
        try:
            data = self._chat("\n\n".join(parts))
        except Exception as exc:
            self.errors.append(f"{sec['title']}: {exc}")
            return self._fallback(items, n)

        picked, used = [], set()
        for row in data.get("items", []):
            try:
                idx = int(row.get("id"))
            except (TypeError, ValueError):
                continue
            if 0 <= idx < len(items) and idx not in used:
                used.add(idx)
                picked.append({"item": items[idx], "title_zh": str(row.get("title_zh") or "").strip(),
                               "summary": str(row.get("summary") or "").strip()})
            if len(picked) >= n:
                break
        return {"overview": str(data.get("overview") or "").strip(), "items": picked}

    def _fallback(self, items: list[Item], n: int) -> dict:
        return {"overview": "", "items": [
            {"item": it, "title_zh": "", "summary": it.snippet} for it in items[:n]]}

    # ------------------------------------------------------------------
    def highlights(self, sections: list[dict]) -> list[str]:
        if not self.enabled:
            return []
        lines = []
        for sec in sections:
            for row in sec["items"][:6]:
                lines.append(f"[{sec['title']}] {row['title_zh'] or row['title']}：{row['summary']}")
            for f in sec.get("facts", [])[:3]:
                lines.append(f"[{sec['title']}] {f}")
        if not lines:
            return []
        prompt = (
            f"读者画像：{self.profile}\n\n以下是今天简报各板块的内容：\n" + "\n".join(lines) +
            "\n\n请写出 5-8 条「今日要点」，覆盖对这位读者最重要的事情（每条不超过 60 字，"
            "以一个贴切的 emoji 开头）。只输出 JSON：{\"highlights\": [\"...\"]}"
        )
        try:
            return [str(h).strip() for h in self._chat(prompt, 1500).get("highlights", []) if str(h).strip()]
        except Exception as exc:
            self.errors.append(f"今日要点: {exc}")
            return []
