"""Convert a lesson Markdown file into Google Docs-friendly Markdown for NotebookLM.

Usage: python3 scripts/lesson_to_doc.py lessons/01-ai-engineer-role.md OUT.md

- Drops the YAML front matter and appends the sources as a plain list.
- Turns <details><summary>X</summary> blocks into inline "**X:**" text,
  because Google Docs does not render collapsible HTML.
"""
import re
import sys


def convert(text: str) -> str:
    _, front, body = text.split("---", 2)
    sources = re.findall(r"- name: (.*)\n\s+url: (.*)\n\s+version: (.*)", front)
    reviewed = re.search(r"reviewed: (\S+)", front)
    body = re.sub(r"<details><summary>(.*?)</summary>\s*", r"**\1:** ", body)
    body = body.replace("</details>", "")
    body = body.replace(
        "You don't need to open any link above. This lesson is the whole lesson.",
        "This lesson is the whole lesson. You don't need to open any links.",
    )
    body = body.strip() + "\n\n---\n\n## Sources"
    if reviewed:
        body += f" (reviewed {reviewed.group(1)})"
    body += "\n\n" + "\n".join(f"- {n} ({v}): {u}" for n, u, v in sources) + "\n"
    return body


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        result = convert(f.read())
    with open(out, "w", encoding="utf-8") as f:
        f.write(result)
