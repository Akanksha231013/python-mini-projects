import argparse
from pathlib import Path
import sys
import markdown

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>{title}</title>
  {style_block}
</head>
<body>
<main>
{content}
</main>
</body>
</html>
"""


def read_css(css_path: Path) -> str:
    if not css_path.exists():
        raise FileNotFoundError(f"CSS file not found: {css_path}")
    return css_path.read_text(encoding="utf-8")

def md_to_html(md_text: str, use_toc: bool = False) -> str:
    extensions = ["fenced_code", "codehilite", "tables", "attr_list"]
    extension_configs = {}
    if use_toc:
        extensions.insert(0, "toc")  # toc extension creates a 'toc' div
        # Add reasonable config for toc if desired (markdown lib default is OK)
    html = markdown.markdown(md_text, extensions=extensions, extension_configs=extension_configs, output_format="html5")
    return html

def output_for_file(md_path: Path, out_dir: Path, css_content: str | None, use_toc: bool):
    md_text = md_path.read_text(encoding="utf-8")
    html_body = md_to_html(md_text, use_toc=use_toc)

    # Title: try first heading, else use file stem
    title = None
    for line in md_text.splitlines():
        if line.strip().startswith("#"):
            title = line.lstrip("#").strip()
            break
    if not title:
        title = md_path.stem

    style_block = ""
    if css_content is not None:
        style_block = f"<style>\n{css_content}\n</style>"
    else:
        style_block = f"<style>\n{DEFAULT_CSS}\n</style>"

    final_html = HTML_TEMPLATE.format(title=title, style_block=style_block, content=html_body)

    out_path = out_dir / (md_path.stem + ".html")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_text(final_html, encoding="utf-8")
    print(f"Wrote: {out_path}")

def main():
    parser = argparse.ArgumentParser(description="Convert Markdown to HTML (single file or directory).")
    parser.add_argument("--input", "-i", required=True, help="Path to a Markdown file or a directory containing .md files")
    parser.add_argument("--output", "-o", required=False, default="html_output", help="Output directory (default: ./html_output)")
    parser.add_argument("--css", "-c", required=False, help="Path to a CSS file to embed in generated HTML")
    parser.add_argument("--toc", action="store_true", help="Add a table of contents (uses markdown 'toc' extension)")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    out_dir = Path(args.output).expanduser().resolve()

    css_content = None
    if args.css:
        css_path = Path(args.css).expanduser().resolve()
        try:
            css_content = read_css(css_path)
        except Exception as e:
            print(f"Error reading CSS file: {e}", file=sys.stderr)
            sys.exit(1)

    if input_path.is_file():
        if input_path.suffix.lower() not in (".md", ".markdown"):
            print("Input file does not appear to be a Markdown file (.md/.markdown).", file=sys.stderr)
            sys.exit(1)
        output_for_file(input_path, out_dir, css_content, args.toc)

    elif input_path.is_dir():
        md_files = sorted([p for p in input_path.iterdir() if p.is_file() and p.suffix.lower() in (".md", ".markdown")])
        if not md_files:
            print("No Markdown files found in directory.", file=sys.stderr)
            sys.exit(1)
        for md in md_files:
            output_for_file(md, out_dir, css_content, args.toc)
    else:
        print("Input path not found.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

reminder>>>?