# LW-0008 — Adopt reference-led image generation

| Field | Value |
| --- | --- |
| ID | LW-0008 |
| Record date | 2026-11-30 |
| Domain | Creative and product |
| Status | Accepted |
| Canonical guidance | [Illustration instructions](../../creative/illustrations/AGENTS.md), [ImageGen references](../../creative/illustrations/imagegen-reference/README.md), and [Book Create](../../.agents/skills/littlewyse-book-create/SKILL.md) |

## Decision and rationale

Use image generation as the default for new Littlewyse illustration artwork. Supply individual character studies from the provided visual reference as actual inputs to preserve identity across poses, scenes, and books. Use its lineup for provisional staging and its story, coloring, and tracing samples for their respective treatments.

The previous book skill directed new art through programmatic SVG. Use exact geometry where an activity depends on it. Review generated work against the references and verify its placed resolution and activity usability before delivery.

## Approval

The 30 November 2026 request directs the production-method transition, designates the supplied visual reference as canonical for generation, and asks for a reusable skill. Existing approval scope for SVG assets, generated artwork review, and commercial release follow the applicable project guidance.

## Related decisions

[LW-0007](0007-consolidate-book-creation.md) continues to govern the book workflow and delivery format. This decision updates its implementation guidance for illustration production.

## Retirement of the SVG workflow

On 30 November 2026 the founder authorized the cleanup after reviewing the file and folder inventory. The [local SVG archive](../../../../output/littlewyse-svg-archive-2026-11-30.tar.gz) preserves Scene Studio, its source assets and tests, the Theo sample, and Liam’s SVG builds, proofs, and review notes. The archived paths are relative to the Studio `projects/` directory. Restore into a separate working directory to inspect or regenerate a legacy proof. The archived sources include the Rubik font, the Hub’s two graphics used for the proofs, and the Noto font files bundled with the Liam v3 proof.

SHA-256 `36f7ceb7645ae58e2efd1c3e0de8fe593a015a056f0736ba4c3928cbfe91ad62`.

The active [Liam book spec](../../products/learning-materials/workspace/liams-big-little-adventure/BOOK_SPEC.md) links the manuscript and extracted activity specification. The [paper materials skill](../../.agents/skills/littlewyse-paper-materials/SKILL.md) records the reviewed bridge-symbol treatment.
