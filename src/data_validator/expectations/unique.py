from .base_expectation import BaseExpectation


class UniqueExpectation(BaseExpectation):

    def __init__(self, column):
        super().__init__(
            expectation_type="expect_column_values_to_be_unique",
            column=column
        )

    def validate(self, df):

        column = self.kwargs["column"]

        if column not in df.columns:
            return {
                "success": False,
                "expectation_type": self.expectation_type,
                "kwargs": self.kwargs,
                "observed_value": "Column not found"
            }

        duplicates = len(df[column]) - len(df[column].drop_duplicates())

        return {
            "success": duplicates == 0,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": duplicates
        }
