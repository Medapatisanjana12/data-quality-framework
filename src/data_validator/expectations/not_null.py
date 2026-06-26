from .base_expectation import BaseExpectation


class NotNullExpectation(BaseExpectation):

    def __init__(self, column):
        super().__init__(
            expectation_type="expect_column_to_not_be_null",
            column=column
        )

    def validate(self, df):

        return {
            "success": True,
            "expectation_type": self.expectation_type,
            "kwargs": self.kwargs,
            "observed_value": None
        }
