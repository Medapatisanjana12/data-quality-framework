from src.data_validator.connectors.csv_connector import CSVConnector
from src.data_validator.expectations.not_null import NotNullExpectation

connector = CSVConnector("examples/users.csv")
df = connector.get_dataframe()

expectation = NotNullExpectation("age")

print(expectation.validate(df))
