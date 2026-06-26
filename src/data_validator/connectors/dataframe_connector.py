from .base import BaseConnector


class DataFrameConnector(BaseConnector):

    def __init__(self, dataframe):
        self.dataframe = dataframe

    def get_dataframe(self):
        return self.dataframe
