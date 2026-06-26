from pprint import pprint

from src.data_validator.engine import ValidationEngine

engine = ValidationEngine(
    config_path="examples/config.yaml",
    data_path="examples/users.csv"
)

report = engine.run()

pprint(report)
