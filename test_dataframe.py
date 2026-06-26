import pandas as pd

from src.data_validator.connectors.dataframe_connector import DataFrameConnector

data = {
    "name": ["Alice", "Bob"],
    "age": [22, 25]
}

df = pd.DataFrame(data)

connector = DataFrameConnector(df)

result = connector.get_dataframe()

print(result)
