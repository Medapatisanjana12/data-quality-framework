from .base_expectation import BaseExpectation


class RowCountExpectation(BaseExpectation):

    def __init__(self, min_value, max_value):
        super().__init__(
            expectation_type="expect_table_row_count_to_be_between",
            min_value=min_value,
            max_value=max_value
        )

    def validate(self, df):

        rows = len(df)

        return {
            "success": self.kwargs["min_value"] <= rows <= self.kwargs["max_value"],
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": rows
        }
