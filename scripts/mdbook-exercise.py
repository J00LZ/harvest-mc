#!/usr/bin/env python3
import json
import re
import sys


MARKER = re.compile(r"^ {0,3}>[ \t]?\[!EXERCISE\][ \t]*$")
QUOTE = re.compile(r"^ {0,3}>[ \t]?(.*)$")
FENCE = re.compile(r"^ {0,3}(?:>[ \t]?)*(?P<fence>`{3,}|~{3,})(?P<rest>.*)$")


def render_exercises(content):
    lines = content.splitlines(keepends=True)
    result = []
    fence_char = None
    fence_length = 0
    index = 0
    while index < len(lines):
        line = lines[index]
        fence = FENCE.match(line)
        if fence:
            marker = fence.group("fence")
            if fence_char is None:
                fence_char, fence_length = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length and not fence.group("rest").strip():
                fence_char = None
        if fence_char is None and MARKER.match(line):
            result.append(
                '<div class="exercise">\n\n<p class="exercise-title">'
                '<svg viewBox="0 0 24 24" width="18" height="18" '
                'fill="none" stroke="currentColor" stroke-width="2" '
                'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
                '<path d="M4 20l4-1 11-11a2.1 2.1 0 0 0-3-3L5 16l-1 4z"/>'
                '<path d="M14.5 6.5l3 3"/>'
                '</svg>Exercise</p>\n\n'
            )
            index += 1
            while index < len(lines):
                quote = QUOTE.match(lines[index])
                if not quote:
                    break
                result.append(quote.group(1) + "\n")
                index += 1
            result.append("\n</div>\n\n")
            continue
        result.append(line)
        index += 1
    return "".join(result)


def process_items(items):
    for item in items:
        if isinstance(item, dict) and "Chapter" in item:
            chapter = item["Chapter"]
            chapter["content"] = render_exercises(chapter["content"])
            process_items(chapter["sub_items"])


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "supports":
        return 0 if len(sys.argv) == 3 and sys.argv[2] == "html" else 1
    if len(sys.argv) != 1:
        raise ValueError("unexpected command-line arguments")

    _, book = json.load(sys.stdin)
    process_items(book["items"])
    json.dump(book, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
