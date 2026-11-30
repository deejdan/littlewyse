"""Build the local CSS view of Littlewyse's canonical sRGB color tokens."""

import argparse
import json
import re
from pathlib import Path


def build_css(source):
    tokens = {}
    for group, entries in source.items():
        if group.startswith("$"):
            continue
        for name, entry in entries.items():
            if not name.startswith("$"):
                tokens[f"{group}.{name}"] = entry["$value"]

    lines = ["/* Generated from brand.tokens.json by build-css.py. */", ":root {"]
    for key, value in tokens.items():
        if re.fullmatch(r"#[0-9A-F]{6}", value):
            css_value = value
        elif value.startswith("{") and value.endswith("}") and value[1:-1] in tokens:
            reference = value[1:-1]
            if not re.fullmatch(r"#[0-9A-F]{6}", tokens[reference]):
                raise ValueError(f"{key} must reference a primitive color")
            css_value = f"var(--lw-{reference.replace('.', '-')})"
        else:
            raise ValueError(f"Invalid color or reference for {key}: {value}")
        lines.append(f"  --lw-{key.replace('.', '-')}: {css_value};")
    return "\n".join([*lines, "}", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the checked-in CSS without writing it")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    css = build_css(json.loads((directory / "brand.tokens.json").read_text(encoding="utf-8")))
    target = directory / "brand.css"
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != css:
            parser.exit(1, "brand.css is stale. Run python3 brand/tokens/build-css.py.\n")
        return
    target.write_text(css, encoding="utf-8")


if __name__ == "__main__":
    main()
