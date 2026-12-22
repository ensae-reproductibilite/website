---
name: sync-opening-boxes
description: Load this skill ONLY when the user explicitly asks to check or update the opening boxes ("Dans ce chapitre" / "In this chapter") of the course chapters (e.g. "update the opening boxes", "check the boxes are still up to date", or invokes /sync-opening-boxes). Do NOT load it automatically after editing a chapter, and do NOT update any box unless the user asked for it.
---

# Sync opening boxes (course website)

Run this skill **only on explicit request** from the user (a ask to check or update the opening boxes, or `/sync-opening-boxes`). Never check or update boxes on your own initiative after editing a chapter.

When run, verify that the opening box of each lecture chapter still matches the chapter content and the running example, and update it where needed, in both languages.

## Scope and limits

- Only the `website` repository. Never touch `application-correction-admin`, `application`, `application-deployment` or any other repository.
- Do not commit, do not run `update-tags.sh`, do not create or push tags.
- Formatting rules: write each paragraph on a **single line** in the source, leave a **blank line before bullet lists**, prefer `**bold**` over `__bold__`.

## The box format

Every lecture chapter in `chapters/` (not the slides) is meant to open with a box that tells the reader what the chapter covers before it starts: a collapsible tip callout, open by default so the reader can fold it.

```markdown
::: {.callout-tip collapse="false" title="Dans ce chapitre"}
**Objectifs**

- ...

**Prérequis** : ...

**Mise en pratique** : ...
:::
```

- **Objectifs / Objectives**: what the reader will be able to do at the end of the chapter, as a bullet list.
- **Prérequis / Prerequisites**: the chapters or skills needed beforehand, with links to the chapters concerned.
- **Mise en pratique / Hands-on practice**: the part of the [running example](chapters/application.qmd) where the chapter is applied, with a link to it.
- The English box uses the title "In this chapter" and the headings "Objectives", "Prerequisites" and "Hands-on practice".
- `linux101.qmd`, `git.qmd` and `yaml101.qmd` have no "Mise en pratique" entry, since no step of the running example is dedicated to them. They keep the "Objectifs" and "Prérequis" entries.

Not all chapters actually have a box yet. Derive the list of chapters that have one by grepping for the box (e.g. `grep -rln 'title="Dans ce chapitre"' chapters/` and `grep -rln 'title="In this chapter"' chapters/`), do not assume every chapter has one. If a lecture chapter has no box, **flag it in the report**; do not create boxes unless the user asks.

## Where the EN box lives

- Chapters with an EN version included from a separate file (`big-data`, `code-quality`, `introduction`, `portability`, `projects-architecture`): the EN box is in `chapters/en/<name>.qmd`.
- Chapters with an inline EN block (e.g. `galerie`): the EN box sits in the `when-profile="en"` block of the same file.
- FR-only chapters (no `content-visible` block): only the FR box exists; flag the missing EN version, do not create it.

## Procedure

1. **List the chapters that have a box** (see above), in both languages.
2. **Forward check** — for each chapter, read its box and skim the chapter content (headings and the parts linked from the box are usually enough): do the objectives still match the content (added/removed notions)? Are the prerequisites still accurate? Does the "Mise en pratique" entry still point to the right step of the running example?
3. **Reverse check** — list the steps of the running example (`chapters/applications/_appliN.qmd`, pulled into `application.qmd`). If a step was added, renamed, moved or removed, find every box whose "Mise en pratique" entry points to it (grep for the step name or number in `chapters/`) and update the link and description.
4. **Update the boxes that drifted**, in both languages (FR box and EN box), keeping the format above. Translate new or changed prose consistently with the rest of the chapter; the fixed headings are given above.
5. **Report** at the end: boxes updated (file, what changed), boxes flagged as drifting but not updated, chapters without a box, broken links to steps. Let the user validate the rendering (`uv run quarto preview`, FR and EN profiles) unless they asked you to run it.
