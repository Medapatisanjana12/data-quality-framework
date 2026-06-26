from src.data_validator.connectors.csv_connector import CSVConnector

connector = CSVConnector("examples/users.csv")

df = connector.get_dataframe()

print(df)
