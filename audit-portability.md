# Audit du chapitre `portability`

Chapitre `portability` — audit du 2026-12-29, révision `e6fe9a0` (modifications non commitées : corrections appliquées pendant l'audit et sur demande utilisateur).

Légende : `- [ ]` à traiter · `- [x]` traité · les arbitrages utilisateur sont notés dans le texte · règle asymétrique pour les slides : constats **slides → chapitre** bienvenus · **aucun constat chapitre → slides** (passe `sync-chapter-slides` séparée) · **aucun constat FR ↔ EN** (passe `sync-translations` séparée).

Arbitrages utilisateur (2026-12-29) : BD-04 (pyproject sans `build-system`), BD-06 (Play with Docker) et BD-07 (multi-stage / healthcheck) écartés — retirés du rapport.

### Bloquant

- [x] **BD-01** — `chapters/portability.qmd:359` : le `CMD` du `Dockerfile` principal était `CMD ["uv", "run", "flask", "run"]` sans `--host=0.0.0.0`, ce qui aurait fait échouer l'exemple `docker run -d -p 8000:5000` + accès `http://localhost:8000/` (Flask écoute par défaut sur `127.0.0.1` dans le conteneur). **Fait (2026-12-29)** : `CMD` corrigé avec `--host=0.0.0.0`, annotation 7 enrichie (rôle de l'option pour le *mapping* de ports) ; rendu de contrôle OK.

### Majeur

- [x] **BD-02** — `chapters/portability.qmd:310-320` : la sortie montrée de `uv add flask` (« Resolved 107 packages », « Uninstalled 4 packages ») ne correspondait pas à un premier `uv add flask` sur projet vierge et contredisait le log de build. **Fait (2026-12-29)** : sortie remplacée par la sortie réelle de la commande, exécutée dans l'environnement (projet `myflaskapp`, `requires-python = ">=3.14"`, pyproject sans `build-system` comme dans l'extrait du chapitre) : `Resolved 8 packages`, `Installed 7 packages` avec les mêmes versions que le log de build ; contrainte du `pyproject.toml` alignée sur le résultat réel (`flask>=3.1.3`) ; rendu de contrôle OK.
- [x] **BD-03** — `chapters/portability.qmd:442-480` et `522-555` : les logs de build ne montraient que 5 étapes alors que le `Dockerfile` en compte 8, les étapes `ENV`/`EXPOSE`/`CMD` étant absentes alors que le texte promet que chaque instruction apparaît. **Fait (2026-12-29)** : les deux logs complétés et renumérotés `[1/8]`–`[8/8]` (bloc `exporting` passé de `#10` à `#13`), prose ajustée (exemples `[1/8]`/`[2/8]`, et mention des instructions `ENV`/`EXPOSE`/`CMD` recalculées après la copie du code dans le second build) ; rendu de contrôle OK.

### Mineur

- [x] **BD-05** — `chapters/portability.qmd:91` et `205` : deux figures étaient hotlinkées en externe (image `dataquest.io`, image `reddit` en URL signée susceptible d'expirer). **Fait (2026-12-29)** : images téléchargées dans `static/portability/` (`dataquest-venv.webp` 1024×576, `reddit-iwomm.jpg` 422×585, formats vérifiés) et référencées en local ; rendu de contrôle OK, images bien copiées dans `_site/static/portability/`.

Contrôle de rendu effectué (`uv run quarto render chapters/portability.qmd`) : plus aucun avertissement côté FR. Reste un avertissement de build venant du fichier anglais `chapters/en/portability.qmd` (note `2-en` définie mais non utilisée), hors périmètre de cet audit FR.
