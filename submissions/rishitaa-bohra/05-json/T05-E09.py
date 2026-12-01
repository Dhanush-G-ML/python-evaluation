import json
from pathlib import Path


class Optional:
    def __init__(self, schema):
        self.schema = schema


def validate(data, schema, path=""):
    errors = []

    # Display (root) when the path is empty
    current_path = path or "(root)"

    # 1. Optional schema
    if isinstance(schema, Optional):
        if data is None:
            return errors

        return validate(data, schema.schema, path)

    # 2. Dictionary schema: value must be an object
    if isinstance(schema, dict):
        if not isinstance(data, dict):
            return [f"{current_path}: expected object, got {type(data).__name__}"]

        for key, subschema in schema.items():
            child_path = f"{path}.{key}" if path else key

            # Missing required key
            if key not in data:
                if not isinstance(subschema, Optional):
                    errors.append(f"{child_path}: missing")
                continue

            errors.extend(validate(data[key], subschema, child_path))

        return errors

    # 3. List schema: value must be an array
    if isinstance(schema, list):
        if not isinstance(data, list):
            return [f"{current_path}: expected array, got {type(data).__name__}"]

        # A list schema must contain exactly one schema
        item_schema = schema[0]

        for index, item in enumerate(data):
            item_path = f"{path}[{index}]"
            errors.extend(validate(item, item_schema, item_path))

        return errors

    # 4. Python type schema
    if isinstance(schema, type):
        # bool is a subclass of int, so handle it separately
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
    file_path = Path(
        r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns"
        r"\Python Training -Interns\05-json\data\users_api.json"
    )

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
