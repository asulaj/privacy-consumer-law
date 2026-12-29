#!/usr/bin/env python3
"""Do the links between our own pages work? Usage: links.py . The pages in tools/guides are checked where build.py puts them."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
broken = [f"{page.relative_to(HERE)}: {link}" for page in sorted(HERE.rglob("*.md"))
          if ".git" not in page.parts and page.parent != HERE / "tools" / "guides"
          for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", page.read_text()))
          if not re.match(r"https?:|mailto:|#", link) and not (page.parent / link.split("#")[0]).exists()]
print("\n".join(broken) or "every link between our pages works")
sys.exit(1 if broken else 0)
