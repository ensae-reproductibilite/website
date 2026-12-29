# Project: course on putting data science projects into production

## What this repository is

This repository holds the chapters, slides and application of the course on putting data science projects into production (https://ensae-reproductibilite.github.io/website/). The course is written for students in data science, statistics and data engineering, and more broadly for anyone working with data who wants to understand what it takes to run and maintain data products in production.

Write for that audience. The site is teaching material, not reference documentation: explanations come before tools, each new concept is motivated by a problem the reader has just met, and jargon is introduced before it is used.

## Working on the website

The chapters of the website are `.qmd` files located in `chapters/`.

- The site is bilingual through Quarto profiles (`_quarto-fr.yml`, `_quarto-en.yml`). Content in both languages sits side by side in `::: {.content-visible when-profile="fr"}` and `when-profile="en"` blocks.
- You only write and edit the **French** content of the site. Never edit, translate or synchronize the English versions (`chapters/en/*.qmd`, `slides/sections/en/*.qmd`, `slides/index-en.qmd`, `title-en` / `description-en` frontmatter fields) on your own initiative — not even to keep them in sync with a French change. Translation is a **separate pass**, run **only when the user explicitly asks for it**, with the `sync-translations` skill (`.agents/skills/sync-translations/SKILL.md`). If you notice that an English version has drifted from the French one, do not fix it: at most, flag it briefly in your report.
- Code chunks are not executed (`eval: false`): code shown in the pages is not checked by the build, so check it against the matching correction in `application-correction-admin`.
- **No headless browser in this environment** (no Chromium, no Playwright): do not attempt screenshots or any other visual check, they cannot run here. After a change, verification means rendering the modified Quarto file (e.g. `uv run quarto render chapters/architecture.qmd`), checking that the build passes, and inspecting the generated HTML in `_site/` when something specific needs checking (presence of an element, table or layout structure...). **Always stop existing servers before rendering**: if a `quarto preview` web server is running in a terminal, kill it first — a running preview watches files and re-renders into `_site/`, which can race with `quarto render` and leave stale or inconsistent HTML to inspect. The preview server process is named **`deno`** (its command line contains `quarto.js preview`), so a name-only check misses it: list candidates with `ps aux | grep -iE "quarto|deno" | grep -v grep`, then kill by PID (`kill <pid>`, or `kill -9 <pid>` if it persists) only the processes whose command line actually contains `preview`. Do **not** kill `lsp.js` processes: they belong to the VS Code Quarto extension, not to a preview server. Avoid `pkill -f "<pattern>"`: the pattern can match your own shell's command line and kill it. Restart the preview afterwards only if the user asks for it.
- **Visual inspection is done only by the user.** You may start `uv run quarto preview` so the user can review the rendering, but never claim a visual validation yourself.
- **No agent attribution.** Never add a `Co-Authored-By` trailer, a "Generated with ..." line or any other mention of an agent to commit messages, merge requests or pull requests. The user is the sole author of every commit.
- **NO PUSH !!** You cannot push code. Only user can.

## Slides

The lecture slides (reveal.js) live in `slides/`, part of the website Quarto project (their reveal.js extensions sit in the root `_extensions/`). They exist in French (`slides/index.qmd`, `sections/`) and English (`slides/index-en.qmd`, `sections/en/`), and are rendered with the website: the `fr` profile renders the French deck to `/website/slides/`, the `en` profile the English one to `/website/en/slides/`. Each chapter embeds its section of the slides in an iframe whose anchor (`#/section-title`) must match a slide title in `slides/sections/`. When you change a chapter's content, check that the matching slides (`slides/sections/*.qmd`) stay consistent, and the other way round.

## Application ("fil rouge")

[chapters/application.qmd](chapters/application.qmd) applies the principles of the lectures to one continuous scenario: the reader inherits a project far from any standard, a single notebook (`dvf.ipynb` in `../application`), that must be put into production and then kept alive. Each exercise ("application") is one step forward towards production.

- The instructions of each step live in `chapters/applications/_appliN.qmd` and are pulled into `application.qmd` with `{{< include >}}`. Code snippets shown in the instructions live in `chapters/applications/code/`.
- `{{< checkpoint appliN ... >}}` (see `_extensions/checkpoint/`) lets a student jump to the expected state after step N. It runs `chapters/applications/overwrite.sh`, which resets the student's repository to the tag `appliN` of `ensae-reproductibilite/application`.
- The steps form a chain. Never introduce in step N a practice the course only teaches later (tests, typing, logging, containers...), and never "fix" the starting project beyond what the current step asks: its flaws are the exercise.
- When you change what a step asks, check the steps that follow: their instructions, snippets and checkpoints must still be consistent with it.

## Related repositories

The application spans four sibling repositories, located on the parent repository of this one (`~/home/work`). You can read context in those repositories if needed for a task, but you must ask before modifying any repository other than this one, even when the task seems to require it.

| Path | Role |
|---|---|
| `.` (website) | The instructions. It is the reference: when in doubt about what a step must contain, the instructions here win. |
| `../application-correction-admin` | Source of truth for the corrections. `src/appliN/` holds the expected project state after step N, `gitops/appliN/` the expected Kubernetes manifests. `update-tags.sh` turns each folder into a tag. It has its own `AGENTS.md`, which applies when working there (propagation of changes to later steps, each step runs on its own, linter from step 2 on, no dependency file before the step that introduces it). |
| `../application` | The starting project (notebook) on `main`, plus one tag per step (`appli1`, `appli2`, ...) used by the checkpoints. |
| `../application-deployment` | The GitOps repository used from the later steps on (around `appli19`/`appli20`). Its tags hold the Kubernetes manifests (`deployment/`, `application.yaml`...) expected at each step. |

Rules across these repositories:

- **Tags are generated, never edited by hand.** The tags of `../application` and `../application-deployment` are produced by `../application-correction-admin/update-tags.sh` from `src/` and `gitops/`. To change a checkpoint, change the corresponding folder in `application-correction-admin` and propagate it to the later steps.
- **Ask before regenerating or pushing tags.** `update-tags.sh` deletes every local tag and force-pushes the new ones, which immediately changes what students get from the checkpoints. Never run it, or create, move, delete or push a tag, without explicit approval.
- **Keep names in sync.** A step name (`appli20a`, `appli25_llm`...) must match across the `_appliN.qmd` file, the `checkpoint` shortcodes, the folders in `application-correction-admin` and the tags. Renaming one means renaming all of them.
- **Keep the instructions and the corrections in sync.** A change to the instructions of a step usually requires a change to its correction in `application-correction-admin`, and the other way round. Report both sides, even if you only touch one.

## Style rules

- **Impersonal tone: no imperative, no second person**: Course prose must not address the reader directly — no second person (« tu », « vous », « ton », « votre »…) and no imperative mood (above all second-person singular imperatives like « pars », « teste », « commence »). Prefer impersonal, declarative formulations that describe and recommend rather than give orders: « Il est généralement préférable de… », « Il est recommandé de… », « Le passage à X ne se justifie que lorsque… ». This applies to all prose (chapters, slides, applications). Apply it to new and edited content; do not mass-rewrite existing passages without an explicit request — flag occurrences instead.
- **Blank line before bullet lists**: In Quarto, always leave a blank line between a paragraph and a bullet list that follows it. Without this blank line, the list may not be rendered as a proper `<ul>` element. This applies to `-`, `*` and `+` bullets.
- **Paragraphs on a single line**: Write each paragraph on a single line in the source file. Do not wrap paragraphs across multiple lines. Quarto/Pandoc joins consecutive lines within a paragraph anyway, so wrapping only makes the source harder to read and diff. This applies to all prose content in `.qmd` files (chapters, slides, applications).
- **Bold syntax**: Prefer `**mot**` over `__mot__` for bold text. Both are valid Pandoc markdown, but `**` is the more common convention and avoids confusion with italic markers.
- **Italic syntax**: Always write italics as `_mot_`, never `*mot*` --- a single convention, unambiguous next to `**bold**`.
- **Dashes**: In `.qmd` source, always write incises as `---` (three ASCII hyphens), never Unicode dashes (`—`, `–`): Pandoc's smart punctuation renders `---` as an em dash (`—`) in the HTML output, and three hyphens are easier to type on any keyboard. Two hyphens (`--`) render as an en dash (`–`) and must not be used for incises.
- **Quotes**: In `.qmd` prose, use straight double quotes `"`, never French guillemets `« »`: easier to type. Smart punctuation renders them as typographic quotes (“ ”) in the HTML output. Inside Quarto attribute values (e.g. `fig-alt="..."`), escape inner double quotes as `\"` so the attribute stays valid.
- **Terminal prompts**: In code blocks showing commands typed in a terminal, prefix every command line with `$ ` (e.g. `$ uv sync`). Do **not** add `$` when the block shows file contents (`.env`, `pyproject.toml`...), command output, or code (Python console, notebook cells).
- **Code block classes**: Match the class to the content. Commands typed in a terminal go in a `bash` code block with the attribute `filename="terminal"` (rendered with a "terminal" title bar); command *output* (logs, `docker ps`, `pytest` output...) goes in a plain `bash` code block; file contents go in a block with the file's language class plus a filename (e.g. `python` with `filename="hello-world.py"`, `toml` with `filename="pyproject.toml"`, or `dockerfile` with the cell option `#| filename: Dockerfile`). Never use the `python` class for shell commands, terminal output, logs or Docker content: it applies Python syntax highlighting to non-Python text. Apply this to new and edited content; flag existing occurrences instead of mass-rewriting without an explicit request. (Note: do not wrap code fences in inline backticks — a fence of N backticks inside an inline code span requires N closing backticks; rephrase instead.)
- **Inline code spans**: Use single backticks for inline code in prose (e.g. `pyproject.toml`, `#5 [1/5] FROM ...`): this is the repo convention. Double backticks are only needed when the span content itself contains a literal backtick (Pandoc rule: a span opened with N backticks must be closed with exactly N backticks, so N=2 permits a single backtick inside the content). Do not use double backticks when the content contains no backtick: the rendering is identical but the source deviates from the convention and is harder to read. Never wrap code fences in inline code spans (see the note in "Code block classes" above).
- **No complex operations in `return` statements**: In code examples (Python, etc.), assign the result of chained or multi-step operations to a named variable on a separate line, then return that variable. Do **not** embed long operation chains (method chaining, multi-line expressions) directly inside a `return (...)` statement. This improves readability, makes debugging easier (intermediate values can be inspected), and keeps `return` statements trivial. For example, prefer:
  ```python
  result = (
      df.loc[df["DEPT"] == "36"]
      .groupby(["AGED", "DEPT"])["IPONDI"]
      .sum().reset_index()
  )
  return result
  ```
  over:
  ```python
  return (
      df.loc[df["DEPT"] == "36"]
      .groupby(["AGED", "DEPT"])["IPONDI"]
      .sum().reset_index()
  )
  ```
- **English technical terms in French content**: Do not systematically translate well-established English technical terms into French. When the English term is more precise or more commonly used, keep it as is and italicize it (e.g. `_notebook_`, `_pipeline_`).
- **Language, framework, tool, package and library names**: Put them in backticks (e.g. `Python`, `Git`, `pytest`), including format, protocol and platform names (`JSON`, `HTML`, `Kubernetes`, `SSP Cloud`) and file/directory paths (`src/preprocess.py`, `data/raw/dvf.csv`). In `filetree` blocks, backtick every file/directory entry consistently (and file names mentioned in comments). Generic acronyms used as common nouns (`API`, `URL`, `URI`) stay in plain text, and attribute values (`fig-alt=...`) are plain text too. For third-party packages or libraries, link the name to its official website or source repository whenever possible (e.g. [`pytest`](https://docs.pytest.org/)).
- **Paths in command output**: Output blocks may show SSP Cloud paths (e.g. `rootdir: /home/onyxia/work/mon-projet` in `pytest` output). This is expected --- the course recommends the SSP Cloud --- so keep them as is; do not replace them with generic paths.
- **Open-source, non-platform-specific tools first.** Stay as much as possible on open-source tools that are not specific to one platform. Do not introduce platform-specific CLIs such as `gh` (GitHub CLI) in the course content: teach the standard tools instead (e.g. the `git` command line).
- **Use callouts for side notes and technical precisions**: When you need to provide an additional note, warning, tip, or important information that complements the main content — including technical precisions that would interrupt the flow of a paragraph (format vs engine distinctions, caveats, limits, « this is not a property of X but of Y ») — use Quarto callouts (e.g. `::: {.callout-note}`, `::: {.callout-warning}`, `::: {.callout-tip}`, `::: {.callout-important}`) placed **below the paragraph** they complement, rather than inline in the prose. Callouts must be **unfolded by default** (`collapse="false"` or no `collapse` attribute): folding should be the exception, not the rule, and only a user decision.
- **ASCII-only identifiers and file paths**: All identifiers (section ids `{#sec-...}`, callout ids `{#nte-...}`, figure ids `{#fig-...}`, table ids `{#tbl-...}`), cross-reference targets (`@sec-...`, `@nte-...`), anchors, and file/directory paths must use **ASCII characters only** — no accents (`é`, `è`, `à`...), no special characters. Write `sec-application-guidee`, never `sec-application-guidée`. This avoids encoding issues in URLs, anchors, and cross-references across browsers and build tools. When FR and EN versions define the same identifier, use the same ASCII-only id (or distinct ASCII suffixes if both are included before profile filtering).
- **Section cross-references (same chapter)**: To point the reader to another section of the same chapter, use Quarto's cross-reference mechanism rather than a markdown anchor link or a quoted section title. Give the target heading an identifier prefixed with `sec-` (e.g. `## Principes de modularité {#sec-principes-modularite}`) and cite it in prose with `@sec-principes-modularite` (e.g. « présentée dans la @sec-principes-modularite », rendered as a clickable « Section 3.1 »). Do not cite a same-chapter section by quoting its title in guillemets or with a `[Titre](#ancre)` link. Links to other chapters (`/chapters/xxx.qmd`, with or without anchor) remain ordinary markdown links.
- **Callout cross-references (same chapter)**: To reference a callout from the prose, use Quarto's native callout cross-references (Quarto ≥ 1.11), not a manual `[texte](#ancre)` link. Give the callout an id prefixed by its type — `nte-` for `.callout-note`, `tip-` for `.callout-tip`, `wrn-` for `.callout-warning`, `cau-` for `.callout-caution`, `imp-` for `.callout-important` (e.g. `:::: {#nte-parquet-metadonnees .callout-note}`) — and cite it in prose with `@nte-parquet-metadonnees`: the link renders as a clickable « Note 1 » and the callout title is automatically prefixed with its number (« Note 1: … »). **Never give a callout an id with a non-callout crossref prefix (`sec-`, `fig-`, `tbl-`, …): the render fails with a FATAL `unknown callout prefix '…'`.** A callout that is never referenced from the prose needs no id (or a neutral, non-crossref prefix if a plain HTML anchor is wanted). When FR and EN versions of a chapter both define a referenced callout, give them **distinct id suffixes** (e.g. `nte-parquet-metadonnees` FR / `nte-parquet-metadata` EN): includes are resolved before profile filtering, so identical ids produce a « Duplicate identifier » warning.
