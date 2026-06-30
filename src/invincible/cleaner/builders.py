from invincible.report import ReportBuilder
from .models import CleaningReport, Anomaly, OperationReport
from datetime import datetime
from typing import Optional, cast

class OperationReportBuilder(ReportBuilder[OperationReport]):
    def __init__(self):
        self._name: Optional[str] = None
        self._description: Optional[str] = None
        self._start: Optional[datetime] = None
        self._end: Optional[datetime] = None
        self._duration: float = 0.0
        self._rows_before: int = 0
        self._rows_after: int = 0
        self._cols_before: int = 0
        self._cols_after: int = 0
        self._anomalies_found: int = 0
        self._anomalies_fixed: int = 0

    def name(self, name: str):
        self._name = name

    def description(self, description: str):
        self._description = description
    
    def start_time(self, start: datetime):
        self._start = start

    def end_time(self, end: datetime):
        self._end = end
        self._duration = (
            cast(datetime, self._end) - cast(datetime, self._start)
        ).total_seconds() * 1000
    
    def mark_start(self):
        self._start = datetime.now()
    
    def mark_end(self):
        self._end = datetime.now()
        self._duration = (
            cast(datetime, self._end) - cast(datetime, self._start)
        ).total_seconds() * 1000

    def table_before(self, rows: int, cols: int):
        self._rows_before = rows
        self._cols_before = cols

    def table_after(self, rows: int, cols: int):
        self._rows_after = rows
        self._cols_after = cols

    def anomalies_found(self, count: int):
        self._anomalies_found = count

    def anomalies_fixed(self, count: int):
        self._anomalies_fixed = count
    
    def build(self):
        return OperationReport(
            name=cast(str, self._name),
            description=cast(str, self._description),
            started_at=cast(datetime, self._start),
            finished_at=cast(datetime, self._end),
            duration_ms=self._duration,
            rows_before=self._rows_before,
            rows_after=self._rows_after,
            cols_before=self._cols_before,
            cols_after=self._cols_after,
            anomalies_found=self._anomalies_found,
            anomalies_fixed=self._anomalies_fixed,
        )

class CleaningReportBuilder(ReportBuilder[CleaningReport]):
    def __init__(self):
        self._operations: list[OperationReport] = []
        self._anomalies: list[Anomaly] = []
    
    def operation(self, operation: OperationReport):
        self._operations.append(operation)

    def anomaly(self, anomaly: Anomaly):
        self._anomalies.append(anomaly)
    
    def build(self):
        return CleaningReport(
            operations=self._operations,
            anomalies=self._anomalies,
            timestamp=datetime.now(),
        )