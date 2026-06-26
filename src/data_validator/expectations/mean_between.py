from .base_expectation import BaseExpectation


class MeanBetweenExpectation(BaseExpectation):

    def __init__(self, column, min_value, max_value):
        super().__init__(
            expectation_type="expect_column_mean_to_be_between",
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

        try:
            mean = df[column].mean()

            return {
                "success": self.kwargs["min_value"] <= mean <= self.kwargs["max_value"],
                "expectation_type": self.expectation_type,
                "kwargs": self.kwargs,
                "observed_value": float(mean)
            }

        except Exception as e:
            return {
                "success": False,
                "expectation_type": self.expectation_type,
                "kwargs": self.kwargs,
                "observed_value": str(e)
            }
