# Littlewyse brand site

A one-page brand introduction for Filipino families, with an activity to try together and an early look at the paper-based books Littlewyse is developing. The site is an owner-private review of the message and design. The book image is a concept and the header mark is a working interpretation of the Wonder Bridge reference.

The [creative website study](../../brand/explorations/README.md) is a separate review package with its own hosting configuration. Site selection and public release still require a founder decision.

## Preview and source

Serve the static files from this directory.

```sh
python3 -m http.server 8359 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8359. The page uses native section links and a print button that prints a one-page activity. The deployment requires no build or browser-side services.

The parent [Littlewyse brand guide](../../brand/guidelines/index.html) owns visual guidance. The site bundles a byte-identical copy of the [canonical generated CSS](../../brand/tokens/brand.css) at `dist/assets/brand.css` so the deployment is self-contained. Refresh it and verify with `cmp ../../brand/tokens/brand.css dist/assets/brand.css` when the palette or its semantic roles change.

The site has no account, form, analytics, or data persistence. The browser's print dialog runs locally. Public release and production artwork follow the founder's approval process in the [constitution](../../foundation/constitution.md#reserved-decisions).

## Asset provenance

The two site images were made with the built-in ImageGen tool for this review. The hero is a synthetic editorial photograph. The book illustration is a synthetic product concept. The source folder contains optimized WebP exports and an additional responsive size for the hero. Rubik Bold 1.100 is a working display typeface. Its [copyright and SIL Open Font License](dist/assets/rubik-license.txt) ship with the original font file.

### Hero image

[Desktop image](dist/assets/leaf-together.webp) · [Mobile image](dist/assets/leaf-together-small.webp)

> Use case: photorealistic-natural. Website hero photograph for Littlewyse, a Filipino childhood-enrichment brand. Landscape 4:3 editorial photograph, top-down at a very slight angle, intimate crop of a Filipino caregiver's hand and a child's small hand drawing the outline of a fallen tropical leaf together in an open cream-paper activity notebook, on a clean matte warm vanilla tabletop. The real green leaf rests by the page, with one cobalt blue paper folder, a Sunshine yellow pencil and just a couple Papaya coral and Fresh Mint accents. Strong warm natural window daylight and truthful texture. The notebook and hands fill the middle of the image and remain legible in a 4:3 crop. Thoughtfully art directed modern print magazine, cheerful and warm, tactile fibers, restrained props, physically plausible hands, candid and calm. No text, type, logos, watermark, faces, digitally rendered elements or other objects. Strong clear composition, one shared activity.

### Book concept image

[Book image](dist/assets/paper-book.webp)

> Use case: product-mockup. Landscape 4:3 website photograph for Littlewyse. A realistic early paper-based activity booklet prototype on a matte Fresh Mint green base, photographed overhead in a quiet warm morning studio. An open cream notebook occupies most of frame, showing a few simple black outlines of different tropical leaves, a big clear blank space, and one childlike gold pencil line. A second thin notebook with a solid Wonder Blue paper cover peeks out beneath. One orange colored pencil and a small fallen real leaf sit alongside. Art-directed premium tactile editorial product photography, physically plausible page edges, soft shadows, fresh uncluttered composition. Important detail stays central through responsive crop. No text, no lettering, no logos, no people, no watermark, no accessories except listed items.
