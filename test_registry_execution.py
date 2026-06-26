from src.data_validator.connectors.csv_connector import CSVConnector
from src.data_validator.config_parser import load_config
from src.data_validator.registry import EXPECTATION_REGISTRY

config = load_config("examples/config.yaml")

connector = CSVConnector("examples/users.csv")

df = connector.get_dataframe()

for exp in config["expectations"]:

    cls = EXPECTATION_REGISTRY[exp["expectation_type"]]

    obj = cls(**exp["kwargs"])

    result = obj.validate(df)

    print(result)
