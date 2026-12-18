# Python Asset Register

## 1. Project Description

The Python Asset Register is a command-line application that helps users maintain a simple record of assets.

Users can:
- Register new assets.
- Store asset ID, name, category, and status.
- Validate asset information.
- Detect duplicate asset IDs.
- Load previously registered asset IDs from a file.
- Save new asset records to a text file.

## 2. Project Structure

```text
asset_register/
├── models.py
├── helpers.py
├── main.py
├── asset_register.txt
├── README.md
└── tests/
    ├── __init__.py
    └── test_asset_register.py
```

### Module Responsibilities

- **models.py:** Defines the `Asset` class.
- **helpers.py:** Contains validation, duplicate checking, and file-loading functions.
- **main.py:** Handles user input and asset registration.
- **tests/:** Contains unit tests for the application.

## 3. Requirements

- Python 3.13 or later.
- No external libraries required.

## 4. How to Run

Open a terminal in the project directory and execute:

```bash
python main.py
```

Follow the prompts to register assets.

## 5. How to Run Tests

Execute the following command from the project root directory:

```bash
python -m unittest discover -s tests -v
```

## 6. Data Storage

Asset records are stored in `asset_register.txt`.

Each record contains:
- Asset ID
- Asset name
- Category
- Status

The application uses append mode to preserve existing records when adding new assets.

## 7. Learning Objectives

This project demonstrates:
- Python classes and objects.
- Modules and imports.
- Functions and reusable code.
- Input validation.
- Exception handling.
- File handling.
- Duplicate detection.
- Unit testing.