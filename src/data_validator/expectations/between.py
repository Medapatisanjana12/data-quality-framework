from .base_expectation import BaseExpectation


class BetweenExpectation(BaseExpectation):

    def __init__(self, column, min_value, max_value):
        super().__init__(
            expectation_type="expect_column_values_to_be_between",
            column=column,
            min_value=min_value,
            max_value=max_value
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

        min_value = self.kwargs["min_value"]
        max_value = self.kwargs["max_value"]

        invalid = (
            (df[column] < min_value)
            | (df[column] > max_value)
        ).sum()

        return {
            "success": invalid == 0,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": int(invalid)
        }
