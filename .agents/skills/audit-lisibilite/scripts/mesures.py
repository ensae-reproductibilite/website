"""Mesures de lisibilité de la partie française d'un chapitre (lecture seule).

Usage : python3 .agents/skills/audit-lisibilite/scripts/mesures.py chapters/<nom>.qmd
Bibliothèque standard uniquement. Les includes ne sont pas suivis.
"""

import re
import sys

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
DIV_OPEN = re.compile(r"^\s*:{3,}\s*\{?[^:\s]")
DIV_CLOSE = re.compile(r"^\s*:{3,}\s*$")
IMAGE = re.compile(r"^\s*!\[(.*)\]\([^()]*(?:\([^()]*\)[^()]*)*\)(\{.*\})?\s*$")
BOLD = re.compile(r"\*\*(.+?)\*\*|(?<!\w)__(.+?)__(?!\w)")
SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀÂÉÈÊÎÔÛÇ`*_\[\"])")
SKIP = re.compile(r"^\s*(\||<|\{\{<|#\|)")


def clean(text):
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"\[@[^\]]*\]|\{[^}]*\}", "", text)
    return text


def count(text):
    return len(re.findall(r"\w[\w'’.\-/]*", clean(text)))


def main(path):
    with open(path, encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    in_front, fence, stack = lines[0] == "---", None, []
    sections = [{"line": 1, "title": "(avant le premier titre)", "level": 0, "words": 0,
                 "bold": 0, "code": 0, "callouts": 0, "figures": 0}]
    paragraphs, sentences, captions = [], [], []
    for number, line in enumerate(lines, 1):
        if in_front:
            in_front = number == 1 or line != "---"
            continue
        mark = FENCE.match(line)
        if fence:
            if mark and mark[1].startswith(fence) and line.strip() == mark[1]:
                fence = None
            continue
        if mark:
            fence = mark[1]
            sections[-1]["code"] += 1
            continue
        if DIV_CLOSE.match(line):
            if stack:
                stack.pop()
            continue
        if DIV_OPEN.match(line):
            stack.append(line)
            if not any('when-profile="en"' in item for item in stack):
                sections[-1]["callouts"] += "callout-" in line
            continue
        if any('when-profile="en"' in item or "filetree" in item for item in stack):
            continue
        in_callout = any("callout-" in item for item in stack)
        heading = re.match(r"^(#{1,6})\s+(.*)", line)
        if heading:
            if not in_callout:
                sections.append({"line": number, "title": clean(heading[2]).strip(),
                                 "level": len(heading[1]), "words": 0, "bold": 0,
                                 "code": 0, "callouts": 0, "figures": 0})
            continue
        image = IMAGE.match(line)
        if image:
            sections[-1]["figures"] += 1
            captions.append((count(image[1]), number))
            continue
        if not line.strip() or SKIP.match(line):
            continue
        words = count(line)
        sections[-1]["words"] += words
        sections[-1]["bold"] += len(BOLD.findall(line))
        paragraphs.append((words, number, len(BOLD.findall(line))))
        sentences += [(count(part), number) for part in SENTENCE_END.split(line)]

    total = sum(item["words"] for item in sections)
    bold = sum(item["bold"] for item in sections)
    print(f"{path} : {total} mots de prose, {bold} passages en gras "
          f"({100 * bold / max(total, 1):.1f} pour 100 mots)")
    print("\nSections (ligne, mots propres, gras, code, callouts, figures)")
    for item in sections:
        print(f"  L{item['line']:<5}{item['words']:>5} mots {item['bold']:>3} gras "
              f"{item['code']:>2} code {item['callouts']:>2} callouts {item['figures']:>2} fig. "
              f"{'#' * item['level']} {item['title']}")
    print("\nParagraphes ou puces de plus de 100 mots")
    for words, number, marks in sorted(paragraphs, reverse=True):
        if words > 100:
            print(f"  L{number:<5}{words:>5} mots {marks:>3} gras")
    print("\nPhrases de plus de 40 mots")
    for words, number in sorted(sentences, reverse=True):
        if words > 40:
            print(f"  L{number:<5}{words:>5} mots")
    print("\nLégendes de plus de 40 mots")
    for words, number in sorted(captions, reverse=True):
        if words > 40:
            print(f"  L{number:<5}{words:>5} mots")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
