"""Read a JSON file or one Excel sheet. Short filenames use the data folder."""

import json

from openpyxl import load_workbook

from config.settings import DATA_DIR


def load_data(filename, sheet_name=None):
    path = DATA_DIR / filename

    if path.suffix.lower() == ".json":
        with path.open("r", encoding="utf-8-sig") as file:
            return json.load(file)

    if path.suffix.lower() != ".xlsx":
        raise ValueError("Choose a .json or .xlsx file.")

    book = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = book[sheet_name] if sheet_name else book.worksheets[0]
        rows = sheet.values
        headers = next(rows, ())
        data = []

        for row in rows:
            if all(value is None for value in row):
                continue

            record = {}
            for key, value in zip(headers, row, strict=True):
                if key is not None:
                    record[key] = "" if value is None else value
            data.append(record)

        return data
    finally:
        book.close()
