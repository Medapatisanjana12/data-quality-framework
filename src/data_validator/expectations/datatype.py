from .base_expectation import BaseExpectation


class TypeExpectation(BaseExpectation):

    def __init__(self, column, type):
        super().__init__(
            expectation_type="expect_column_values_to_be_of_type",
            column=column,
            type=type
        )

    def validate(self, df):

        column = self.kwargs["column"]
        required_type = self.kwargs["type"]

        if column not in df.columns:
            return {
                "success": False,
                "expectation_type": self.expectation_type,
                "kwargs": self.kwargs,
                "observed_value": "Column not found"
            }

        actual = str(df[column].dtype)

        return {
            "success": actual == required_type,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": actual
        }
