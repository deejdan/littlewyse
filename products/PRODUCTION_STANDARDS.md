# Littlewyse book production standards

These standards govern initial Littlewyse book releases. The [book workflow](process.md#books) applies them during blueprinting, composition, and review. The [brand guide](../brand/guidelines/index.html) and [asset instructions](../creative/illustrations/AGENTS.md) own visual identity and reuse guidance.

## Physical format

| Item | Requirement |
| --- | --- |
| Sheet and open spread | A3 landscape, 420 × 297 mm |
| Finished page | A4 portrait, 210 × 297 mm |
| Printing and binding | Double-sided printing, then fold and saddle-stitch with center staples |
| Cover | Premium, stiff cover material compatible with folding and saddle stitching |
| Interior | Paper suitable for drawing, tracing, and coloring with the intended tools |

Keep exact stock, weights, grain direction, scoring, staple positions, printer tolerances, and any added finishing configurable until validated. Check fold quality, cover and page handling, opacity and show-through, mark-making feel, and feed limits on a physical proof when available.

## Pagination and allocation

Count the front cover, inside front cover, inside back cover, and back cover as four physical pages, even if an inside cover is blank. Count every additional side. Each folded duplex sheet yields four pages. The complete physical total must be divisible by four.

Use sequential reader face numbers starting at 1 for the front cover. In a left-to-right book, actual openings pair an even left face with the next odd right face, starting at 2–3. Use reader face numbers to verify facing-page activities, regardless of the imposed PDF side or printed folio. Keep clues, paths, and required drawing areas usable around the fold.

An optional starting proposal is 30 creative interior pages, with 18 dedicated to story and 12 to activities. With four cover surfaces this gives 34 pages. Propose two meaningful supplementary pages to reach 36, and approve their content and position as part of the blueprint. For other allocations, count shared pages once in the physical total and record their area and roles separately. Use supplementary content when needed without displacing approved story or activities. Recheck facing positions whenever pages move.

## Layout and artwork

Every front cover carries the Littlewyse Wonder Bridge logo lockup, a Black-weight (900) title and Bold-weight (700) or heavier supporting copy. Follow [Paper Materials](../.agents/skills/littlewyse-paper-materials/SKILL.md#brand-and-layout) for logo sourcing and type treatment.

Plan edge-to-edge illustration for covers and scene-led pages, including spreads that continue through the fold. Keep text, folios, activity targets, and critical features within safe exterior and fold-side margins. Establish bleed, trim, and stock allowances with the printer for production, and distinguish an edge-to-edge digital proof from a physically verified print. Keep white or quiet working space where an activity needs it.

Use clear hierarchy, age-appropriate type and spacing, strong contrast, and generous working space. Keep text editable in source and typeset it separately from generated art. Use licensed fonts with suitable glyph coverage and embed them in the PDF. Preserve vector linework where practical and check raster art at its effective placed size. Aim for 300 ppi for continuous-tone art unless an agreed printer specification or documented proof supports another target.

Use a quiet area in the illustration for story text, with a local translucent wash or gradient for contrast where needed. Let the full-page scene remain visible around and below the copy. On coloring pages, choose story-appropriate text color and preserve clear, open areas for the child's marks.

## Delivery and printing

Deliver one complete `<book-slug>.pdf` already imposed for a folded booklet. Each PDF page is one landscape A3 sheet side containing two full-size portrait A4 reader faces. Include every planned face, including blank cover surfaces. Keep reading-order proofs and editable sources internally.

Order sheets from outermost to innermost, with front then reverse for each sheet. For a left-to-right book with `N` reader faces and zero-based sheet index `i`, place `[N − 2i | 1 + 2i]` on the front and `[2 + 2i | N − 1 − 2i]` on the reverse. For eight reader faces the PDF order is `8 | 1`, `2 | 7`, `6 | 3`, `4 | 5`.

Print the imposed PDF on A3 landscape at actual size (100%), duplex, with printer booklet mode off. Start with short-edge flipping and verify orientation with a folded test for the target printer. Nest the sheets in order, then fold and saddle-stitch on the center line. Keep staple-mark overlays in internal proofs.

## Preflight and review

- Reopen the final PDF and check the filename, landscape A3 page boxes, two A4 panels per side and the complete imposition map. Verify that all four cover positions and all reader faces appear once, the total reader face count is divisible by four, and reversing the imposition reconstructs the approved reading sequence and facing activities.
- Render every page and inspect at readable size, including paired views for spreads and an actual-size check of type and working areas. Look for clipping, overlapping content, missing glyphs, weak contrast, unsafe margins, and problems near the fold.
- Compare the final text with the approved manuscript and activity copy. Follow only the story pages and story passages to check coherence, pacing, page turns, emotional progression and resolution when activities are skipped.
- Compare art with the book's approved visual references. Check character identity, expressions, continuity, resolution, placement, and reproduction rights within the intended use.
- Work through every activity using the final page art. Check counts, matches, routes, prompts, answer criteria, accessibility and pencil or crayon space. For open-ended activities check that the invitation, response options, and working area support the intended action.
- Record findings, fixes, and the reviewed version in `BOOK_SPEC.md`. Re-render and verify corrections, including any dependent pages. Distinguish completed digital QA from physical checks that require a printer. Disclose unresolved limitations and keep developmental intentions distinct from clinically validated outcomes. [Research and human review rules](../foundation/constitution.md#research-safety-and-human-review)
