from pydantic import BaseModel
from datetime import datetime

class OperationReport(BaseModel):
    name: str
    description: str
    started_at: datetime
    finished_at: datetime
    duration_ms: float
    rows_before: int
    rows_after: int
    cols_before: int
    cols_after: int
    anomalies_found: int
    anomalies_fixed: int