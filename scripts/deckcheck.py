#!/usr/bin/env python3
"""Check a single-file HTML deck before it is presented or shared.

ppt-personal by vanimartech, MIT License.
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

LIMITS = {"live": 35, "read": 110}
UNFINISHED = re.compile(r"\bTODO\b|\bTBD\b|lorem ipsum|待補|待確認", re.I)
LABELS = {
    "agenda", "overview", "introduction", "background", "market analysis", "summary",
    "conclusion", "conclusions", "next steps", "thank you", "thanks", "q&a", "questions",
    "目錄", "大綱", "簡介", "背景", "背景介紹", "市場分析", "總結", "結論", "謝謝", "謝謝聆聽", "感謝聆聽",
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CJK = re.compile(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]")
REMOTE = re.compile(r"^(https?:)?//", re.I)
HEX = re.compile(r"#[0-9a-f]{3,8}\b", re.I)


def weigh(text):
    """Count words. Two CJK characters weigh about as much as one English word."""
    cjk = len(CJK.findall(text))
    return len(re.findall(r"[^\W_]+(?:['’.,:-][^\W_]+)*", CJK.sub(" ", text))) + (cjk + 1) // 2


class Deck(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang, self.title, self.css = "", "", ""
        self.slides, self.remote, self.inline_colors = [], [], 0
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "section" and "section" not in self.stack:
            self.slides.append({"layout": a.get("data-layout", ""), "text": "", "headline": "", "no_alt": 0})
        if tag == "img" and "alt" not in a and self.slides:
            self.slides[-1]["no_alt"] += 1
        sources = [a.get("src", ""), a.get("poster", "")]
        if tag == "link":
            sources.append(a.get("href", ""))
        self.remote += [s for s in sources if REMOTE.match(s)]
        self.inline_colors += len(HEX.findall(a.get("style", "")))
        if tag not in VOID:
            self.stack.append(tag)
        elif tag == "br":
            self.handle_data(" ")

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack.pop() != tag:
                pass
        if tag in ("p", "li", "h1", "h2", "h3", "div", "td", "th"):
            self.handle_data(" ")

    def handle_data(self, data):
        if "style" in self.stack:
            self.css += data
        elif "title" in self.stack and "section" not in self.stack:
            self.title += data
        elif "section" in self.stack and "script" not in self.stack:
            slide = self.slides[-1]
            slide["text"] += data
            if {"h1", "h2"} & set(self.stack):
                slide["headline"] += data


def judge(html, mode="live"):
    deck = Deck()
    deck.feed(html)
    deck.close()
    out = []

    def add(level, slide, message):
        out.append({"level": level, "slide": slide, "message": message})

    if not deck.slides:
        add("FIX", 0, "No <section> slides found.")
        return out
    css = re.sub(r"/\*.*?\*/", "", deck.css, flags=re.S)
    if not deck.lang:
        add("FIX", 0, "Set the lang attribute on <html>.")
    if not deck.title.strip():
        add("FIX", 0, "Give the deck a <title>.")
    elif UNFINISHED.search(deck.title):
        add("FIX", 0, "The <title> is still a placeholder.")
    remote = deck.remote + [u for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", css) if REMOTE.match(u)]
    remote += re.findall(r"@import\s+['\"]((?:https?:)?//[^'\"]+)", css)
    for url in remote:
        add("REVIEW", 0, f"Needs the internet on stage: {url[:80]}")
    if "prefers-reduced-motion" not in css:
        add("FIX", 0, "Respect the reduced motion setting.")
    loose = len(HEX.findall(re.sub(r":root\s*\{[^}]*\}", "", css))) + deck.inline_colors
    if loose > 6:
        add("REVIEW", 0, f"{loose} colors are written outside :root. Move them into the style sheet of the deck.")

    for number, slide in enumerate(deck.slides, 1):
        text = " ".join(slide["text"].split())
        headline = " ".join(slide["headline"].split())
        if UNFINISHED.search(text):
            add("FIX", number, "Unfinished text is still on the slide.")
        if not headline:
            add("FIX", number, "No h1 or h2, so the slide has no stated point.")
        elif headline.lower().strip(" .!?:。！？：") in LABELS:
            add("REVIEW", number, f'"{headline}" is a label. Say the conclusion instead.')
        if slide["no_alt"]:
            add("FIX", number, f"{slide['no_alt']} image(s) without alt text.")
        words = weigh(text)
        if words > LIMITS[mode]:
            add("REVIEW", number, f"{words} words, limit for {mode} is {LIMITS[mode]}. Split the slide.")
        trio = [s["layout"] for s in deck.slides[max(0, number - 3):number]]
        if len(trio) == 3 and trio[0] and len(set(trio)) == 1:
            add("REVIEW", number, f'Third "{trio[0]}" layout in a row.')
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a single-file HTML deck.")
    parser.add_argument("deck", type=Path)
    parser.add_argument("--mode", choices=LIMITS, default="live", help="live: presented by a person. read: sent as a file.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        html = args.deck.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read {args.deck}: {error}", file=sys.stderr)
        return 2
    found = judge(html, args.mode)
    if args.json:
        print(json.dumps(found, ensure_ascii=False, indent=2))
    else:
        for item in found:
            place = f"slide {item['slide']}" if item["slide"] else "deck"
            print(f"{item['level']:6} {place:9} {item['message']}")
        fixes = sum(item["level"] == "FIX" for item in found)
        print(f"{fixes} to fix, {len(found) - fixes} to review")
    return int(any(item["level"] == "FIX" for item in found))


if __name__ == "__main__":
    sys.exit(main())
