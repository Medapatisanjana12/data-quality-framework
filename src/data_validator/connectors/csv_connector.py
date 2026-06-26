import pandas as pd

from .base import BaseConnector
from ..exceptions import DataValidationError


class CSVConnector(BaseConnector):

    def __init__(self, file_path):
        self.file_path = file_path

    def get_dataframe(self):
        try:
            df = pd.read_csv(self.file_path)
            return df

        except FileNotFoundError:
            raise DataValidationError(
                f"CSV file not found: {self.file_path}"
            )

        except pd.errors.EmptyDataError:
            raise DataValidationError(
                "CSV file is empty."
            )

        except pd.errors.ParserError:
            raise DataValidationError(
                "CSV parsing failed."
            )

        except Exception as e:
            raise DataValidationError(str(e))
