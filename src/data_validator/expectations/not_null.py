from .base_expectation import BaseExpectation


class NotNullExpectation(BaseExpectation):

    def __init__(self, column):
        super().__init__(
            expectation_type="expect_column_to_not_be_null",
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

        null_count = df[column].isnull().sum()

        return {
            "success": null_count == 0,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": int(null_count)
        }
