from abc import ABC, abstractmethod

class ReportBuilder[ReportType](ABC):
    @abstractmethod
    def build(self) -> ReportType:
        pass