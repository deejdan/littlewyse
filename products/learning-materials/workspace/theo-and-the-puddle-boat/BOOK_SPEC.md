# Theo and the Puddle Boat

**Create · Revised branded A3 booklet proof · 30 November 2026**

## Creative brief

The request calls for the Littlewyse Book Create skill, Theo as the lead, one front cover, and three story pages as a short-prompt test.

The direction is an English read-aloud for ages 4–6 featuring Littlewyse’s established Theo. After the rain, his paper boat gets caught on a twig. Theo spots a small pool held back by a leaf and lets the water run into the puddle to float the boat free. The chance to launch it again gives Theo and Mommy Joy a small moment of shared play. The child gets a little suspense and the satisfaction of spotting what Theo spots. The caregiver gets a familiar after-rain moment to enjoy together.

All three story pages are dedicated to the narrative. The activity allocation for this sample is zero.

## Page blueprint v1

The reading-order proof has eight A4 portrait faces. Two nested duplex A3 sheets yield the physical booklet. The cover and three story pages are the four requested content faces. The remaining faces provide the other cover surfaces and a wordless closing vignette. The activity inventory is empty. There are no instructions, targets, answers, or required facing interactions.

The founder revised the delivery and cover treatment after reviewing the first proof. Apply the [v2 changes below](#pdf-proof-v2-and-qa) to blueprint v1.

Plan full-bleed compositions with a starting 16 mm clearance for live copy and critical details, including at the fold. Set selectable text separately. Use the [Liam v9 visual benchmark](../liams-big-little-adventure/a3-imagegen-proof/art-notes.md#approved-v9-visual-reference). Set the cover in Nunito Black with deep blue and warm orange lettering and a white exterior outline. Set the story in deep blue Fredoka over light, quiet parts of the artwork. The gloss, paper, bleed and trim allowances await a printer proof.

### Face 1 · Front cover

**Theo and the Puddle Boat**

*Illustration direction.* At puddle height, Theo crouches over a yellow paper boat. A few ripples catch the light around the boat. Center the two-line title in the quiet upper portion and keep Theo’s glasses and the boat readable at thumbnail size. The title is the only cover copy.

### Face 2 · Inside front cover

Blank, with no copy or illustration. It faces the first story page so the opening starts on the right.

### Face 3 · Story page 1

When the rain stopped, Theo set his yellow paper boat in the puddle by the gate.

“All aboard!” he said.

The boat spun once and sailed away. Then its point caught under a twig.

*Illustration direction.* Show Theo at the launch point and the boat visibly caught on the far side of the puddle. Water has pooled behind a leaf near Theo. The leaf is a small but readable clue before the turn. Set copy over the quiet upper-left gate wall. The caught boat carries the question into the turn.

### Face 4 · Story page 2

Theo reached. His fingers came up one splash short.

Then he saw a little pool of rainwater behind a leaf. He lifted the leaf by its stem.

Whoosh! Water rushed into the puddle and nudged the boat free.

*Illustration direction.* Bring the viewpoint close to Theo’s hand. Show the raised leaf, the current reaching the boat, and the boat swinging clear of the twig. Keep the puddle layout consistent with face 3. Reserve the upper-left area for copy. Face 5 answers where the boat goes, with independent art on each side of the opening.

### Face 5 · Story page 3

The boat floated right to Mommy Joy’s slipper. She scooped it up and held it out to Theo.

“Again?” she asked.

Theo grinned. “Only if you say ‘All aboard!’”

*Illustration direction.* Show Mommy Joy holding the softened paper boat low enough for Theo to take it. Include her slipper beside the near edge of the puddle. Keep their faces and gestures clear, with the now-quiet puddle between them. Place the short exchanges over the light upper portion. The repeated “All aboard!” closes the story before the turn.

### Face 6 · Wordless closing vignette

One small ripple in the puddle and a soft reflection of the gate, centered low on a pale field. No copy. The vignette faces the blank inside back cover and gives the ending a quiet pause.

### Face 7 · Inside back cover

Blank, with no copy or illustration.

### Face 8 · Back cover

Extend the front cover’s after-rain colors with a sparse view of the path, one fallen leaf, and an empty puddle. No copy. Use the same crop height and color along the spine edge as the front cover for continuity on the outside sheet.

## References and production status

- Attach the canonical [Theo](../../../../creative/illustrations/imagegen-reference/theo.png) and [Mommy Joy](../../../../creative/illustrations/imagegen-reference/mommy-joy.png) studies for the relevant scenes. Use the approved generation scope in [LW-0008](../../../../foundation/decisions/0008-adopt-reference-led-image-generation.md). Mommy Joy’s slippers are a scene-specific footwear choice. Match her other identifying features to the study.
- The Wonder Bridge mark has prior sample placement approval. The [brand asset register](../../../../brand/README.md#internal-asset-reference) still lists the source and usage terms as unresolved. The proposed proof uses title-led cover art and no marks on any face.
- Preflight plan includes checking eight portrait A4 page boxes, the 2–3, 4–5, and 6–7 openings, embedded fonts, selectable proof text against these exact passages, character and boat continuity, safe margins and raster resolution. Record actual digital QA and any unavailable physical checks with the proof. [Production standards](../../../PRODUCTION_STANDARDS.md)
- 30 November 2026 · Interpreted “Let’s go” in reply to the four-face manuscript preview as approval to proceed with its brief and story direction.
- 30 November 2026 · The founder approved blueprint v1 and authorized PDF creation in reply to the blueprint review: “approve. create the pdf”. This covers the eight-face proof, exact manuscript, wordless vignette and title-only treatment.

## PDF proof v2 and QA

- The founder requested a folded A3 output and a Littlewyse-branded front cover with heavier type on 30 November 2026. The updated cover places the Wonder Bridge lockup above a Nunito Black (900) title, with the full-weight blue and orange letterforms inside exterior white outlines. The logo comes from the founder-approved Liam v9 visual proof and is used for internal review under [LW-0009](../../../../foundation/decisions/0009-standardize-folded-a3-booklets-and-covers.md).
- Delivery file is `output/pdf/theo-and-the-puddle-boat.pdf` in the Studio workspace. Build it from this directory with `python3 build.py /path/to/theo-and-the-puddle-boat.pdf` using Pillow, pypdf and ReportLab. The build uses the approved manuscript above, the six selected PNGs in `art/`, and the bundled SIL OFL Nunito and Fredoka fonts in the neighboring Liam proof workspace. The [ImageGen prompts](art/prompts.md) document the scene and reference provenance.
- Reviewed the cover alongside the first story page before generating the remainder. Compared Theo and Mommy Joy with the canonical studies and reviewed the paper boat and yard across the story. The front and back share the path, sky and palette as separate cover compositions. A visible scene break at the fold remains in the exterior pair.
- Verified eight full-size, upright A4 reader panels and exact selectable story text. The four A3 landscape PDF sides are ordered `8 | 1`, `2 | 7`, `6 | 3`, `4 | 5` for the two nested sheets. The second PDF side is intentionally blank and carries both inside covers. Reopened the imposed PDF, checked panel text and images, and inspected all four rendered sides. The activity inventory is empty.
- Full-page art places at 127 effective ppi against the 300 ppi print target. The PDF is a digital review proof. Physical stock, bleed, printer settings, duplex alignment, folding and color on paper remain unverified.
