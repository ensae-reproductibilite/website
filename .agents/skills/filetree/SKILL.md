---
name: filetree
description: Load this skill whenever the user asks to create or modify a file tree / arborescence / directory structure in a Quarto document (.qmd). Use it when the user says "arborescence", "filetree", "tree structure", "directory tree", or asks to show the structure of a project/folder hierarchy.
---

# Filetree — Beautiful file trees in Quarto documents

Use this skill **whenever the user asks for an arborescence** (file tree, directory structure, tree view) in a `.qmd` file. The course website has a custom Quarto extension (`_extensions/linogaliana/filetree/`) that transforms a nested bullet list inside a `::: {.filetree}` div into a beautiful VSCode-style file explorer with icons, collapsible folders, and optional group labels.

## When to use this skill

- User asks for an "arborescence", "filetree", "tree structure", "directory tree"
- User wants to show the structure of a project, dataset, or folder hierarchy
- User references existing filetree examples in `chapters/architecture.qmd`

## Syntax reference

### Basic structure

````markdown
::: {.filetree}
- `folder_name`
  - `file.py` # Optional comment after the hash
  - `subfolder`
    - `another_file.txt`
:::
```

### Key rules

1. **Wrap in a div**: Always use `::: {.filetree}` ... `:::` (three colons each side).
2. **Nested bullet list**: Use `-` bullets with 2-space indentation per level.
3. **Backticks for names**: Put file/folder names in backticks, especially if they contain `_` (to avoid Markdown italic interpretation).
4. **Comments**: Add `# comment` after a name for an optional gray annotation.
5. **Folders**: A line is treated as a folder if it has a sub-list (children) OR if its name ends with `/`.

### Group labels (annotations on the right)

Use curly braces to annotate groups of consecutive lines with a label displayed on the right side:

````markdown
::: {.filetree}
- `src` {Code source
  - `main.py` # Point d'entrée
  - `utils.py` }
- `tests` {Tests}
  - `test_main.py`
- `README.md` {Documentation}
:::
```

- ` {Label` (space + open brace + label) at end of line **opens** a group.
- ` }` (space + close brace) at end of line **closes** a group.
- ` {Label}` (open + label + close on same line) creates a **single-line** group.
- The label is centered vertically on the group.

### Div options

| Option | Example | Effect |
|--------|---------|--------|
| `open-depth=N` | `::: {.filetree open-depth=1}` | Folders at depth >= N are collapsed initially (default: all expanded) |
| `label-width=L` | `::: {.filetree label-width=20em}` | Width of the group label column (default: 16em) |
| `static` | `::: {.filetree static=true}` | Static tree: always expanded, no chevron, no collapse interaction |

### Icons

Icons are automatically assigned based on file/folder names (Material Icon Theme):

- **Folders**: `src` → folder-src, `data` → folder-database, `notebooks` → folder-jupyter, `tests`/`test` → folder-test, `docs`/`doc` → folder-docs, `.github` → folder-github, `docker` → folder-docker, `kubernetes`/`k8s`/`deployment` → folder-kubernetes, etc.
- **Files**: `.py` → Python, `.ipynb` → Jupyter, `.md` → Markdown, `.qmd` → Quarto, `.csv` → table, `.parquet` → database, `.toml` → TOML, `.yaml`/`.yml` → YAML, `.json` → JSON, `.sh` → console, etc.
- **Special files**: `README.md` → readme icon, `.gitignore` → git icon, `pyproject.toml` → Python icon, `uv.lock` → uv icon, `.env*` → tune icon, `Dockerfile` → docker icon.

## Examples from the codebase

### Simple project structure (from architecture.qmd)

````markdown
::: {.filetree}
- `main.py` # Chef d'orchestre, à la racine du projet
- `src` {Modules
  - `get_data.py` # Récupération des données
  - `preprocess.py` # Pré-traitement des données
  - `train.py` # Entraînement du modèle
  - `predict.py` # Prédiction }
:::
```

### Data science project (from architecture.qmd)

````markdown
::: {.filetree}
- `pyproject.toml` # Déclaration du projet et de ses dépendances
- `.env.example` # Variables d'environnement attendues
- `main.py` # Chef d'orchestre
- `src`
  - `nom_du_projet` {Code source
    - `__init__.py`
    - `config.py` # Variables et configuration
    - `dataset.py` # Téléchargement des données
    - `modeling`
      - `train.py` # Entraînement
      - `predict.py` # Inférence }
- `tests` {Tests
  - `test_dataset.py` }
- `notebooks` {Notebooks
  - `exploration.ipynb` }
- `reports` {Productions
  - `figures/` # Graphiques }
:::
```

### Partitioned Parquet dataset (Hive convention)

````markdown
::: {.filetree}
- `data`
  - `RPindividus_partitionne`
    - `REGION=24`
      - `DEPT=18`
        - `part-0.parquet`
      - `DEPT=28`
        - `part-0.parquet`
      - `DEPT=36`
        - `part-0.parquet`
    - `REGION=...`
      - `DEPT=...`
        - `part-0.parquet`
:::
```

## Style rules (from AGENTS.md)

- **Backticks**: Always wrap file/folder names in backticks (`` `name` ``), especially with `_`.
- **Blank line**: Leave a blank line before the `::: {.filetree}` block if it follows a paragraph.
- **Impersonal tone**: Comments after `#` should be descriptive, not imperative.
- **Paragraphs on single line**: Each bullet line is its own line (this is a list, not a paragraph).

## Verification

After adding or modifying a filetree:
1. Render the file: `uv run quarto render chapters/<file>.qmd`
2. Check the build passes without errors.
3. If needed, inspect the generated HTML in `_site/` to verify the tree structure.

**Important**: Always stop any running `quarto preview` server (process named `deno` with `quarto.js preview`) before rendering, to avoid race conditions.
