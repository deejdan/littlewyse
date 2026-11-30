# Littlewyse color tokens

[brand.tokens.json](brand.tokens.json) is the single source for Littlewyse's exact sRGB values and semantic aliases. The five colors under `brand` are approved by the founder in [LW-0004](../../foundation/decisions/0004-adopt-curious-and-joyful-palette.md). The `neutral` and `color` groups supply supporting usage defaults for reading, actions, and accessible applications.

- **Print and design tools.** Read the JSON values as sRGB references. Ask the printer for the output profile and proof colors on the chosen stock. Keep print specs with the product job.
- **Web.** Import [brand.css](brand.css) and use the semantic roles for recurring functions. Use primitives when the application calls for a specific brand color. Start with the guide's pairing recipes, then check actual colors, focus, component states and content.
- **Publication and change.** Read the [brand guide](../guidelines/index.html) and record meaningful changes under the [decision process](../../foundation/decisions/README.md). Keep experiments in `explorations/`.

Run from the Littlewyse project folder after changing the JSON.

```sh
python3 brand/tokens/build-css.py
python3 brand/tokens/build-css.py --check
```
