import pandas as pd

from src.data_validator.expectations.not_null import NotNullExpectation

data = {
    "id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"]
}

df = pd.DataFrame(data)

expectation = NotNullExpectation("name")

result = expectation.validate(df)

print(result)
