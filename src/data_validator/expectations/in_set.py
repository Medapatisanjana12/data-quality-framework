from .base_expectation import BaseExpectation


class InSetExpectation(BaseExpectation):

    def __init__(self, column, value_set):
        super().__init__(
            expectation_type="expect_column_values_to_be_in_set",
            column=column,
            value_set=value_set
        )

    def validate(self, df):

        column = self.kwargs["column"]
        value_set = self.kwargs["value_set"]

        if column not in df.columns:
            return {
                "success": False,
                "expectation_type": self.expectation_type,
                "kwargs": self.kwargs,
                "observed_value": "Column not found"
            }

        invalid = (~df[column].isin(value_set)).sum()

        return {
            "success": invalid == 0,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": int(invalid)
        }
