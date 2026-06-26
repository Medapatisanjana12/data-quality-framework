import pandas as pd

from src.data_validator.expectations.not_null import NotNullExpectation


def test_not_null_success():

    df = pd.DataFrame({
        "age": [21, 25, 30]
    })

    expectation = NotNullExpectation("age")

    result = expectation.validate(df)

    assert result["success"] is True


def test_not_null_failure():

    df = pd.DataFrame({
        "age": [20, None, 30]
    })

    expectation = NotNullExpectation("age")

    result = expectation.validate(df)

    assert result["success"] is False
    assert result["observed_value"] == 1
