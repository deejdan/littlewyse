# Littlewyse products

Products are where Littlewyse develops individual creative works. The [foundation](../foundation/company.md) explains why we create. [Brand](../brand/README.md) guides how we express ourselves. [Creative](../creative/illustrations/README.md) owns reusable assets and systems. The [apps directory](../apps/) houses software and operational tools.

| Product | Starting point |
| --- | --- |
| [Learning materials](learning-materials/README.md) | Littlewyse’s first product, grounded in the paper-first decision |

## Book workspaces

Use [Book Create](../.agents/skills/littlewyse-book-create/SKILL.md) and the [production standards](PRODUCTION_STANDARDS.md). Resume the existing book workspace when one exists. Otherwise, put a new book under the relevant product's `workspace/<book-slug>/`. Paper learning books default to [Learning materials](learning-materials/README.md). Choose a working slug if the title is open.

Use one `BOOK_SPEC.md` for the book brief, creative decisions, approval history, blueprint, and QA. Store editable sources and internal proofs next to it as needed, and record how to regenerate the final PDF. Link the spec from the parent product when it helps with resumption. For this book-specific workspace the spec serves as the brief and progress record.

## Set up or resume a workspace

1. Look for an existing product before creating one. Use a lowercase kebab-case folder for a confirmed new product and add it to the index above.
2. Start with a `README.md` and a `brief.md` based on the [brief template](templates/brief.md). Add the other directories as soon as there is work for them. Adapt the layout to the product where it helps.
3. To resume, read the product README, brief, and linked decisions and artifacts. Update those records in place after meaningful changes. The [creative process](process.md) defines when a stage advances.

| Location | What belongs there |
| --- | --- |
| `README.md` | Overview, current stage and progress, agreed direction, meaningful decisions and approvals, latest deliverable links, and open questions or concerns |
| `brief.md` | Creative intent, audience, objectives, constraints, and desired experience |
| `explorations/` | Research, ideas, alternatives, and experiments |
| `workspace/` | Active work, editable sources, prototypes, and review notes |
| `releases/` | Approved, versioned deliverables placed through a separate release process |

Keep the README short and link to supporting work. If a story or activity has its own creative cycle within a product, record its stage and brief alongside the overall product state. A section in the existing records is enough to start.

Record the date, creator, approval scope, and an identifiable reference when available. Link to the version reviewed. If approved work reopens, preserve that version and make revisions in a new working version.
