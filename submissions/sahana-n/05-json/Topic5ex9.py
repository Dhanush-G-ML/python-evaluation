import json


class Optional:
    def __init__(self, schema):
        self.schema = schema


def type_name(value):
    return type(value).__name__


def validate(data, schema, path=""):
    errors = []

    # Optional
    if isinstance(schema, Optional):
        if data is None:
            return []
        return validate(data, schema.schema, path)

    # Type schema (str, int, bool, float)
    if schema in (str, int, bool, float):
        if schema is int:
            # bool is a subclass of int, reject it
            if type(data) is not int:
                errors.append(
                    f"{path or '(root)'}: expected int, got {type_name(data)}"
                )

        elif schema is bool:
            if type(data) is not bool:
                errors.append(
                    f"{path or '(root)'}: expected bool, got {type_name(data)}"
                )

        elif not isinstance(data, schema):
            errors.append(
                f"{path or '(root)'}: expected {schema.__name__}, got {type_name(data)}"
            )

        return errors

    # Dictionary schema
    if isinstance(schema, dict):
        if not isinstance(data, dict):
            errors.append(
                f"{path or '(root)'}: expected object, got {type_name(data)}"
            )
            return errors

        for key, sub_schema in schema.items():

            # Optional key
            if isinstance(sub_schema, Optional):
                if key not in data or data[key] is None:
                    continue

                child_path = key if not path else f"{path}.{key}"

                errors.extend(
                    validate(data[key], sub_schema.schema, child_path)
                )

            # Required key
            else:
                if key not in data:
                    child_path = key if not path else f"{path}.{key}"

                    errors.append(f"{child_path}: missing")
                    continue

                child_path = key if not path else f"{path}.{key}"

                errors.extend(
                    validate(data[key], sub_schema, child_path)
                )

        return errors

    # List schema
    if isinstance(schema, list):
        if not isinstance(data, list):
            errors.append(
                f"{path or '(root)'}: expected array, got {type_name(data)}"
            )
            return errors

        item_schema = schema[0]

        for index, item in enumerate(data):
            item_path = f"{path}[{index}]"

            errors.extend(
                validate(item, item_schema, item_path)
            )

        return errors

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
        "country": str,
    }),
}

RESPONSE_SCHEMA = {
    "status": str,
    "page": int,
    "total": int,
    "data": [USER_SCHEMA],
}


def main():
    with open("data/users_api.json", encoding="utf-8") as f:
        response = json.load(f)

    errors = validate(response, RESPONSE_SCHEMA)

    print(f"Errors found: {len(errors)}")

    for error in errors:
        print(f" - {error}")

    good_user = {
        "id": 1,
        "name": "A",
        "email": "a@x.org",
        "active": True,
        "roles": [],
    }

    print(
        "Good document:",
        validate(good_user, USER_SCHEMA)
    )

    print(
        "Not an object:",
        validate([1, 2], USER_SCHEMA)
    )


if __name__ == "__main__":
    main()