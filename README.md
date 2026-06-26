# Data Quality Validation Framework

A lightweight data quality validation framework inspired by Great Expectations. This project validates CSV datasets against configurable expectations defined in YAML or JSON files.

---

## Features

- CSV and Pandas DataFrame support
- YAML and JSON configuration files
- Seven built-in data quality expectations
- JSON validation reports
- Command Line Interface (CLI)
- Object-Oriented Design
- Docker support
- Unit testing using pytest

---

## Project Structure

```
data-quality-framework/

├── examples/
│   ├── users.csv
│   └── config.yaml
│
├── src/
│   └── data_validator/
│       ├── cli.py
│       ├── engine.py
│       ├── report.py
│       ├── registry.py
│       ├── config_parser.py
│       ├── exceptions.py
│       │
│       ├── connectors/
│       │
│       └── expectations/
│
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd data-quality-framework
```

Create virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

```bash
python -m src.data_validator.cli run \
--config examples/config.yaml \
--data examples/users.csv \
--output validation_report.json
```

---

## Running Tests

```bash
pytest
```

---

## Docker

Build

```bash
docker compose build
```

Run

```bash
docker compose up
```

---

## Supported Expectations

- expect_column_to_not_be_null
- expect_column_values_to_be_unique
- expect_column_values_to_be_of_type
- expect_column_values_to_be_in_set
- expect_column_values_to_be_between
- expect_column_mean_to_be_between
- expect_table_row_count_to_be_between

---

## Example Configuration

```yaml
dataset_name: users_dataset

expectations:

  - expectation_type: expect_column_to_not_be_null
    kwargs:
      column: age

  - expectation_type: expect_column_values_to_be_unique
    kwargs:
      column: id
```

---

## Example Output

```json
{
    "dataset_name": "users_dataset",
    "overall_success": false,
    "results": [
        {
            "success": false,
            "expectation_type": "expect_column_to_not_be_null",
            "observed_value": 1
        }
    ]
}
```

---

## Technologies Used

- Python 3
- Pandas
- PyYAML
- Pytest
- Docker

---

## Author

Sanjana Medapati
