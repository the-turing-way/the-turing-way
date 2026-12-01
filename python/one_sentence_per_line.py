#!/usr/bin/env python3
"""Put each sentence of a Markdown file on its own line (in place).

Usage: python one_sentence_per_line.py notes.md [-o output.md] [-n]
"""
import argparse
import difflib
import re
import sys
from pathlib import Path

# Things that must never be split: inline code, links/images, HTML tags, bare URLs
PROTECT = re.compile(r"`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]+>|https?://\S+")
# Sentence end (. ! ?, optional closing quote/bracket), whitespace, then a capital
BOUNDARY = re.compile(r"([.!?]+[\"')\]*_]*)\s+(?=[\"'(\[*_]*[A-Z\0])")
ABBREVIATIONS = {"e.g.", "i.e.", "etc.", "vs.", "cf.", "mr.", "mrs.", "ms.",
                 "dr.", "prof.", "st.", "approx.", "no.", "fig."}
# Optional blockquote markers, indentation, list marker and task checkbox
PREFIX = re.compile(
    r"^(?P<prefix>(?:\s*>)*\s*(?:(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?)?)(?P<body>.*)$"
)
FENCE = re.compile(r"^\s*(```|~~~)")
SKIP = re.compile(r"^\s*(#|\||<|\[[^\]]+\]:|(-{3,}|\*{3,}|_{3,})\s*$)")


def split_sentences(text: str) -> list[str]:
    stash: list[str] = []

    def hide(m):
        stash.append(m.group(0))
        return f"\0{len(stash) - 1}\0"

    text = PROTECT.sub(hide, text)
    parts, start = [], 0
    for m in BOUNDARY.finditer(text):
        chunk = text[start:m.end(1)]
        words = chunk.split()
        if words and words[-1].lower().lstrip("\"'([*_") in ABBREVIATIONS:
            continue
        parts.append(chunk)
        start = m.end()
    parts.append(text[start:])
    return [re.sub(r"\0(\d+)\0", lambda m: stash[int(m.group(1))], p) for p in parts]


def convert(text: str) -> str:
    out, in_fence, lines = [], False, text.split("\n")
    for i, line in enumerate(lines):
        # YAML front matter at the very top
        if i == 0 and line.strip() == "---":
            in_fence = "frontmatter"
            out.append(line)
            continue
        if in_fence == "frontmatter":
            out.append(line)
            if line.strip() in ("---", "..."):
                in_fence = False
            continue
        # Fenced code blocks
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence or not line.strip() or SKIP.match(line):
            out.append(line)
            continue

        m = PREFIX.match(line)
        prefix, body = m.group("prefix"), m.group("body")
        trailing = body[len(body.rstrip()):]  # keep "  " hard line breaks
        sentences = split_sentences(body.rstrip())
        if len(sentences) == 1:
            out.append(line)
            continue
        # Continuation lines: keep "> " markers, replace bullet/number with spaces
        cont = re.sub(r"[-*+]|\d+[.)]|\[[ xX]\]", lambda b: " " * len(b.group()), prefix)
        out.append(prefix + sentences[0])
        out.extend(cont + s for s in sentences[1:])
        out[-1] += trailing
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", type=Path)
    ap.add_argument("-o", "--output", type=Path, help="write here instead of in place")
    ap.add_argument("-n", "--dry-run", action="store_true",
                    help="show a diff of the changes without writing anything")
    args = ap.parse_args()
    text = args.file.read_text(encoding="utf-8")
    result = convert(text)
    if args.dry_run:
        diff = list(difflib.unified_diff(
            text.splitlines(), result.splitlines(),
            fromfile=str(args.file), tofile=f"{args.file} (converted)", lineterm=""))
        print("\n".join(diff) if diff else "No changes needed.")
        sys.exit(1 if diff else 0)  # non-zero lets CI fail when changes are needed
    (args.output or args.file).write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
