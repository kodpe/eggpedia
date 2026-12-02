import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
def read(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"{path}: duplicate key {key}")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
schema = read(DATA / "egg.schema.json")
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
ids = []
numbers = set()
for path in sorted((DATA / "eggs").glob("*.json")):
    egg = read(path)
    errors = list(validator.iter_errors(egg))
    if errors:
        raise SystemExit(f"{path}: " + "; ".join(e.message for e in errors))
    if egg["id"] != path.stem or egg["number"] in numbers:
        raise SystemExit(f"{path}: inconsistent ID or duplicate number")
    ids.append(egg["id"])
    numbers.add(egg["number"])
index = DATA / "index.json"
expected = sorted(ids)
if not expected or read(index) != expected:
    raise SystemExit("Catalogue index does not match entry files. Update data/index.json.")
print(f"Validated {len(ids)} entries.")
