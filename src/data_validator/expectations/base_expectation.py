from abc import ABC, abstractmethod


class BaseExpectation(ABC):
    """
    Abstract base class for all expectations.
    Every expectation must inherit from this class.
    """

    def __init__(self, expectation_type: str, **kwargs):
        self.expectation_type = expectation_type
        self.kwargs = kwargs

    @abstractmethod
    def validate(self, df) -> dict:
        """
        Execute validation on the DataFrame.

        Returns:
            {
                "success": bool,
                "expectation_type": str,
                "kwargs": dict,
                "observed_value": any
            }
        """
        pass
