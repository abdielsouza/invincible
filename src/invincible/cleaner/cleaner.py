from .operations import *
from .contexts import CleaningContext
from functools import reduce
import pandas as pd

class Cleaner:
    """
    The `Cleaner` class stores data cleaning operations
    and put them in action.
    """

    def __init__(self, df: pd.DataFrame):
        self._df: pd.DataFrame = df.copy()
        self._operations: list[CleaningOperation] = []
    
    def add(self, operation: CleaningOperation):
        self._operations.append(operation)
        return self

    def clean(self):
        context = reduce(
            lambda ctx, operation: operation.apply(ctx),
            self._operations,
            CleaningContext(self._df)
        )

        return context.dataframe, context.report_builder.build()
    
    def drop_duplicates(self):
        return self.add(DropDuplicates())

    def strip_strings(self):
        return self.add(StripStrings())