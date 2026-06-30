from pydantic import BaseModel
from datetime import datetime

from .anomaly import Anomaly
from .operation_report import OperationReport

class CleaningReport(BaseModel):
    operations: list[OperationReport]
    anomalies: list[Anomaly]
    timestamp: datetime