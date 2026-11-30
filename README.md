# Littlewyse

Littlewyse is a childhood enrichment company that helps families make discovery and shared play part of everyday life. This workspace holds the operating knowledge behind that work, from company decisions and research to future design assets and product specifications. The company is establishing its operating foundation in Phase 1. [Company profile](foundation/company.md) · [Current scope](foundation/roadmap.md#current-phase)

Start with [AGENTS.md](AGENTS.md) for how to work here. Humans and agents can bring evidence, drafts, prototypes, and recommendations. Relevant experts and families inform suitability and usability. The founder approves reserved decisions under the [constitution](foundation/constitution.md) and [decision process](foundation/decisions/README.md).

## Knowledge ownership

| Location | What it owns |
| --- | --- |
| [Company profile](foundation/company.md) | Identity, founder motivation, intended personality, and working positioning |
| [Constitution](foundation/constitution.md) | Principles, approval boundaries, and amendments |
| [Strategy](foundation/strategy.md) | Business approach, market and product hypotheses, validation, and strategic risks |
| [Roadmap](foundation/roadmap.md) | Current phase, the two execution tracks, dependencies, and completion criteria |
| [Decision records](foundation/decisions/README.md) | The evidence, approval, and history behind significant choices. Link from the affected canonical documents. |
| [Brand](brand/README.md) | Company-wide visual standards, approved colors, Wonder Bridge reference, and brand explorations |
| `creative/` | Shared creative assets and standards, starting with the [illustration library](creative/illustrations/README.md) |
| [Products](products/README.md) | Individual creative works, review records, and shared [book production standards](products/PRODUCTION_STANDARDS.md) |
| `apps/` | Software and operational tools, including the [private brand review site](apps/brand-site/README.md) |

Open Littlewyse as the Codex project. For a complete illustrated book, invoke [`$littlewyse-book-create`](.agents/skills/littlewyse-book-create/SKILL.md) with as much of the idea as you have. For standalone creative work or another product, use [`$littlewyse-create`](.agents/skills/littlewyse-create/SKILL.md). The [product index](products/README.md) covers workspace setup and continuity. The [creative process](products/process.md) defines the stages and approvals.

**Proposed ownership across systems.** Littlewyse owns current company knowledge, approved standards, research, assets, product specifications, and workflows. PersonalOS owns historical founder discussion and personal reflections. Todoist owns personal commitments and actionable tasks. Studio Home owns shared studio conventions, agent roles, skills, and templates. In adopted engineering projects, use Studio Home's issue and PR workflow for engineering work and link to the corresponding company decision. The Business Hub is a historical planning reference. Any ongoing use of the Hub as a tracker needs an explicit owner and a link to the canonical plan.

Studio Home treats `studio/` as a workspace, `home/` as the shared Git repository, and `projects/` as the location for independent project checkouts. Littlewyse uses the project location and a portable Studio Home lookup in [AGENTS.md](AGENTS.md). This folder currently lacks a Git root and project registration. Studio adoption and version-control setup are open decisions that require separate authorization.

### Future domain owners

These proposed directories open as their work begins. Add an index or scoped `AGENTS.md` that identifies their sources, review rules, and output locations when the domain needs them.

| Domain | Intended ownership |
| --- | --- |
| `knowledge/` | Research, evidence notes, developmental objectives, and reviewed activity patterns |
| `marketing/` | Audience and channel experiments, communications, and approved public materials |
| `operations/` | Company procedures, permissions, approved operating records, and validation processes |
| `tools/` | Small, company-specific scripts and deterministic validation |

## Knowledge classifications

Label substantive material at the document, section, or item level where its status might otherwise be unclear.

| Classification | Meaning |
| --- | --- |
| **Established** | Explicitly confirmed company direction. |
| **Proposed** | A recommendation awaiting a decision. |
| **Hypothesis** | An assumption that needs investigation or validation, even when the founder approves testing it. |
| **Verified evidence** | An observation or finding supported by identifiable, credible sources, with its scope and limitations recorded. |
| **Open question** | An unresolved issue that can affect decisions or work. |
| **Superseded** | Historical material whose authority ended. Link to the replacement and preserve the rationale. |

Use relative links and lowercase kebab case for new file and asset names. Preserve established paths when they serve working references. Keep routine changes in Git history once version control is authorized. Use [decision records](foundation/decisions/README.md) for consequential changes and preserve source traceability. Keep credentials, sensitive child information, and unnecessary personal data out of shared files and Git.

## Source notes

- **Littlewyse Phase 1 founder brief, supplied with this assignment.** It establishes the current company wording, scope, authority boundaries, first product direction, and roadmaps. The supplied brief served as the project instructions. A separately named `LITTLEWYSE_INSTRUCTIONS.md` was unavailable in the workspace and Drive search.
- **PersonalOS founding vision and business strategy.** Inspected the Little Wyse section, including the founder-confirmed planning sequence and creative asset direction. This is historical context. Use the current spelling, identity wording, and active Phase 1 scope from the founder brief. Earlier preferences about collection size, themes, and format details still require product decisions. [Ideas — Inbox & Incubation](https://docs.google.com/document/d/1m500YHSgX-P4rqWFsXj01TQ1YXV5l00QSe7C26rmfJw/edit)
- **Studio Home.** Inspected local entry instructions, culture, operating model, software workflow, adoption guidance, and project bridge template. Shared roles, skills, and verification practices can be reused proportionately. Studio Home’s project registry and engineering workflow remain available for explicitly adopted software work.
- **Littlewyse Business Hub.** Inspected the neighboring project's README and bundled blueprint, plus the standalone Hub HTML in Studio output. The Hub uses different mission wording, eight planning stages, a timed sprint, example budgets and scorecards, and a project-specific logo and palette. This foundation uses the current mission in the [company profile](foundation/company.md) and the five agreed business phases in the [roadmap](foundation/roadmap.md). The Hub’s story-led format, timing, capital and KPI assumptions, and visual assets have no approval evidence here as company-wide choices. Browser-local founder edits were unavailable, and the Hub’s underlying shared conversation could not be retrieved. Bring any later explicit approvals into the decision process before applying them. [Shared Business Hub blueprint](https://chatgpt.com/share/6b093a67-7338-83ec-bf92-4a12a8410585)
- **External references.** The [strategy's landscape section](foundation/strategy.md#competitive-landscape) records a limited catalog check and explains what it supports.
