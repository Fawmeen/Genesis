"""Check the published lesson request schema against offline fixtures."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator


def main():
    root = Path(__file__).resolve().parents[1]
    path = root / "packages" / "contracts" / "lesson.schema.json"
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    request = {"values": [2, 5, 8, 12, 16, 23, 38], "target": 23}
    validator.validate(request)
    validator.validate(dict(request, index=1))

    invalid_requests = {
        "missing target": {"values": request["values"]},
        "empty values": dict(request, values=[]),
        "boolean target": dict(request, target=True),
        "out-of-range index": dict(request, index=31),
        "unexpected property": dict(request, score=99),
    }
    for name, invalid_request in invalid_requests.items():
        if validator.is_valid(invalid_request):
            raise ValueError(f"{path.name} accepted an invalid fixture: {name}")

    print(f"{path.name}: 2 valid fixtures accepted, 5 invalid fixtures rejected.")


if __name__ == "__main__":
    main()
