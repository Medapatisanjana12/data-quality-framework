from abc import ABC, abstractmethod


class BaseConnector(ABC):

    @abstractmethod
    def get_dataframe(self):
        """
        Returns a pandas DataFrame.
        """
        pass
