from .builders import CleaningReportBuilder
import pandas as pd

class CleaningContext:
    def __init__(self, dataframe: pd.DataFrame):
        self._dataframe = dataframe
        self._report_builder = CleaningReportBuilder()
    
    @property
    def dataframe(self):
        return self._dataframe
    
    @property
    def report_builder(self):
        return self._report_builder
    
    @dataframe.setter
    def dataframe(self, value: pd.DataFrame):
        self._dataframe = value