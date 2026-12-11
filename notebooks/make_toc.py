import json
import re,sys


def make_toc(notebook_path):
    with open(notebook_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    toc = ["## Table of Contents"]
    for cell in nb["cells"]:
        if cell["cell_type"] == "markdown":
            for line in cell["source"]:
                match = re.match(r"^(#+)\s+(.*)", line.strip())
                if match:
                    level = len(match.group(1))
                    title = match.group(2).strip()
                    # Jupyter automatically generates anchor IDs
                    # by replacing spaces with hyphens
                    anchor = re.sub(r"[^\w\s-]", "", title).replace(" ", "-")
                    indent = "  " * (level - 1)
                    toc.append(f"{indent}- [{title}](#{anchor})")

    print("\n".join(toc))

if __name__ == '__main__':

    notebook_path = sys.argv[1]
    make_toc(notebook_path)
