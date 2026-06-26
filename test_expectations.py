from src.data_validator.connectors.csv_connector import CSVConnector
from src.data_validator.expectations.not_null import NotNullExpectation
from src.data_validator.expectations.unique import UniqueExpectation
from src.data_validator.expectations.datatype import TypeExpectation
from src.data_validator.expectations.in_set import InSetExpectation
from src.data_validator.expectations.between import BetweenExpectation
from src.data_validator.expectations.mean_between import MeanBetweenExpectation
from src.data_validator.expectations.row_count import RowCountExpectation

connector = CSVConnector("examples/users.csv")
df = connector.get_dataframe()

tests = [
    NotNullExpectation("age"),
    UniqueExpectation("id"),
    TypeExpectation("age", "float64"),
    InSetExpectation("status", ["active", "inactive", "pending"]),
    BetweenExpectation("age", 18, 60),
    MeanBetweenExpectation("age", 20, 40),
    RowCountExpectation(1, 100)
]

for test in tests:
    print(test.validate(df))
