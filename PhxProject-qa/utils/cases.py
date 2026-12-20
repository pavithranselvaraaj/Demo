"""Rules for the supplied SauceDemo suites. Other tests can call load_data directly."""

from decimal import Decimal, InvalidOperation

from utils.data_loader import load_data


def load_login_cases(source):
    if source == "json":
        users = load_data("login.json")
    elif source == "excel":
        users = load_data("test_data.xlsx", "Login")
    else:
        raise ValueError(f"Unknown source: {source}")

    if not isinstance(users, list) or not users:
        raise ValueError(f"{source} needs at least one login case.")

    seen = set()
    for number, user in enumerate(users, start=1):
        fields = ("id", "username", "password", "outcome", "expected")
        if not isinstance(user, dict) or not all(isinstance(user.get(k), str) for k in fields):
            raise ValueError(f"{source} login case {number} needs text fields {fields}.")
        case_id = user["id"]
        if not case_id.strip() or case_id in seen:
            raise ValueError(f"{source} login case {number} needs a unique, non-empty id.")
        if user["outcome"] not in ("success", "error") or not user["expected"]:
            raise ValueError(f"Check outcome and expected in {source} login case {number}.")
        seen.add(case_id)
    return users


def load_shopping(source):
    if source == "json":
        data = load_data("shopping.json")
    elif source == "excel":
        products = load_data("test_data.xlsx", "Product")
        customers = load_data("test_data.xlsx", "Customer")
        if len(products) != 1 or len(customers) != 1:
            raise ValueError("Product and Customer must each have one row below the headers.")
        data = {"product": products[0], "customer": customers[0]}
    else:
        raise ValueError(f"Unknown source: {source}")

    for key, fields in (
        ("product", ("slug", "name", "price")),
        ("customer", ("first_name", "last_name", "postal_code")),
    ):
        record = data.get(key) if isinstance(data, dict) else None
        if not isinstance(record, dict) or not all(
            record.get(field) is not None and str(record[field]).strip() for field in fields
        ):
            raise ValueError(f"Check {source} {key} fields: {fields}.")
    try:
        price = Decimal(str(data["product"]["price"]))
        if not price.is_finite() or price < 0 or price != price.quantize(Decimal("0.01")):
            raise InvalidOperation
    except InvalidOperation as exc:
        raise ValueError(f"Check {source} product price. Example: 29.99") from exc
    data["product"]["price"] = f"{price:.2f}"
    return data
