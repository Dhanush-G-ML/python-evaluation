# T05-E09 - Challenge: validate JSON against a hand-written schema
#
# Write `validate(data, schema, path="")` that returns a list of error strings (empty when valid). A schema is built from:
#
# - a Python type (`str`, `int`, `bool`, `float`) - the value must be of that type; a `bool` is not accepted where `int` is expected;
# - a dictionary of `key: schema` - the value must be an object; every key is required unless wrapped in `Optional`; extra keys are allowed;
# - a list with one element, `[schema]` - the value must be an array and every item must match;
# - `Optional(schema)` (a small class you write) - the key may be missing or `null`.
#
# Error format: `<path>: missing`, `<path>: expected <type>, got <type>` (type names such as `str`, `int`, `NoneType`), `<path>: expected object, got <type>`, `<path>: expected array, got <type>`. Paths look like `data[6].address.city`; for the root use `(root)`.
#
# Validate `data/users_api.json` against the schema below, print `Errors found: <n>` and each error as ` - <error>`, then print the result for one good user document and for the non-object value `[1, 2]`.

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]

class Optional:
    def __init__(self, schema):
        self.schema = schema


def validate(data, schema, path=""):
    errors = []

    current_path = path or "(root)"

    if isinstance(schema, Optional):
        if data is None:
            return errors

        return validate(data, schema.schema, path)

    if isinstance(schema, dict):
        if not isinstance(data, dict):
            return [f"{current_path}: expected object, got {type(data).__name__}"]

        for key, subschema in schema.items():
            child_path = f"{path}.{key}" if path else key

            if key not in data:
                if not isinstance(subschema, Optional):
                    errors.append(f"{child_path}: missing")
                continue

            errors.extend(validate(data[key], subschema, child_path))

        return errors

    if isinstance(schema, list):
        if not isinstance(data, list):
            return [f"{current_path}: expected array, got {type(data).__name__}"]

        item_schema = schema[0]

        for index, item in enumerate(data):
            item_path = f"{path}[{index}]"
            errors.extend(validate(item, item_schema, item_path))

        return errors

    if isinstance(schema, type):
        if schema is int:
            valid = type(data) is int
        else:
            valid = isinstance(data, schema)

        if not valid:
            errors.append(
                f"{current_path}: expected {schema.__name__}, "
                f"got {type(data).__name__}"
            )

    return errors


USER_SCHEMA = {
    "id": int,
    "name": str,
    "email": str,
    "active": bool,
    "roles": [str],
    "last_login": Optional(str),
    "address": Optional({
        "city": str,
        "country": str
    }),
}

RESPONSE_SCHEMA = {
    "status": str,
    "page": int,
    "total": int,
    "data": [USER_SCHEMA]
}


if __name__ == "__main__":
    file_path = BASE_DIR / "exercises/05-json/data/users_api.json"

    with file_path.open("r", encoding="utf-8") as file:
        document = json.load(file)

    errors = validate(document, RESPONSE_SCHEMA)

    print(f"Errors found: {len(errors)}")
    for error in errors:
        print(f" - {error}")

    good_document = {
        "id": 1,
        "name": "A",
        "email": "a@x.org",
        "active": True,
        "roles": []
    }

    print("Good document:", validate(good_document, USER_SCHEMA))
    print("Not an object:", validate([1, 2], USER_SCHEMA))
