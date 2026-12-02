# Eggpedia

Each entry is stored in `data/eggs/<id>.json`. Follow `data/egg.schema.json` exactly, use a unique permanent number and ID matching the filename, then add the ID to the alphabetically sorted `data/index.json`. Run `pip install jsonschema==4.23.0` and `python scripts/validate.py` before committing. GitHub Actions checks every push and pull request. Protect the main branch with the validation check to prevent invalid merges; the workflow alone does not prevent direct pushes. Serve the site over HTTP locally with `python -m http.server`.

Every entry requires complete `translations.en`, `translations.fr` and `translations.es` objects. Bibliographic source titles remain shared in their original form. The language selector persists locally and supports `?lang=fr` or `?lang=es` before the hash route.
