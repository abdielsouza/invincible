from abc import ABC, abstractmethod
from invincible.cleaner.contexts import CleaningContext
from invincible.cleaner.builders import OperationReportBuilder

class CleaningOperation(ABC):
    """
    The `CleaningOperation` class represents a transformation
    that can be applied to a dataset to clean it.
    """
    name: str
    description: str

    def __init__(self):
        self._builder = OperationReportBuilder()

    @abstractmethod
    def apply(self, context: CleaningContext) -> CleaningContext:
        """
        It applies a new transformation in a dataframe,
        returning the modified object.

        :param df: The dataframe to be transformed.
        :type df: pd.DataFrame

        :returns: The transformed dataframe.
        :rtype: pd.DataFrame
        """