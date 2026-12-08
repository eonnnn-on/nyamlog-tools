#!/usr/bin/env python3
"""모아로그 링크 페이지 빌드 스크립트.

links.json 을 읽어서 index.html 을 만든다. 카드 추가·수정은 links.json만 고치고
`python3 build.py` 를 실행한 뒤 커밋하면 된다. (외부 의존성 없음, Python 3 표준 라이브러리만 사용)
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def fmt_date(iso: str) -> str:
    """2026-12-08 -> 12.08"""
    y, m, d = iso.split("-")
    return f"{int(m):02d}.{int(d):02d}"


def render_cards(items: list[dict]) -> str:
    out = []
    for item in items:
        out.append(
            '      <a class="card" href="{url}" target="_blank" rel="noopener sponsored nofollow">\n'
            '        <span class="thumb"><img src="{image}" alt="{alt}" width="240" height="240" loading="lazy" decoding="async"></span>\n'
            '        <span class="info">\n'
            '          <span class="title">{title}</span>\n'
            '          <span class="meta"><b>{price}</b><span class="src">{source}</span></span>\n'
            "        </span>\n"
            '        <svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>\n'
            "      </a>".format(
                url=esc(item["url"]),
                image=esc(item["image"]),
                alt=esc(item["title"]),
                title=esc(item["title"]),
                price=esc(item["price"]),
                source=esc(item["source"]),
            )
        )
    return "\n".join(out)


def build() -> Path:
    data = json.loads((ROOT / "links.json").read_text(encoding="utf-8"))
    p = data["profile"]
    pin = data["pinned"]

    tpl = (ROOT / "template.html").read_text(encoding="utf-8")
    html_out = (
        tpl.replace("{{NAME}}", esc(p["name"]))
        .replace("{{HANDLE}}", esc(p["handle"]))
        .replace("{{TAGLINE}}", esc(p["tagline"]))
        .replace("{{AVATAR}}", esc(p["avatar"]))
        .replace("{{BLOG}}", esc(p["blog"]))
        .replace("{{THREADS}}", esc(p["threads"]))
        .replace("{{PIN_TITLE}}", esc(pin["title"]))
        .replace("{{PIN_SUB}}", esc(pin["sub"]))
        .replace("{{PIN_URL}}", esc(pin["url"]))
        .replace("{{SECTION_TITLE}}", esc(data["sectionTitle"]))
        .replace("{{UPDATED}}", fmt_date(data["updated"]))
        .replace("{{CARDS}}", render_cards(data["items"]))
        .replace("{{DISCLOSURE}}", esc(data["disclosure"]))
    )

    target = ROOT / "index.html"
    target.write_text(html_out, encoding="utf-8")
    print(f"built {target} ({len(data['items'])} cards, updated {data['updated']})")
    return target


if __name__ == "__main__":
    build()
