import pandas as pd

from src.data_validator.expectations.unique import UniqueExpectation


def test_unique_success():

    df = pd.DataFrame({
        "id": [1, 2, 3]
    })

    expectation = UniqueExpectation("id")

    result = expectation.validate(df)

    assert result["success"] is True


def test_unique_failure():

    df = pd.DataFrame({
        "id": [1, 1, 2]
    })

    expectation = UniqueExpectation("id")

    result = expectation.validate(df)

    assert result["success"] is False
