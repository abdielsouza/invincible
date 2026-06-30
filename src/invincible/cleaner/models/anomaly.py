from pydantic import BaseModel
from enum import StrEnum
from typing import Optional, Any
from uuid import uuid4

class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class AnomalyType(StrEnum):
    MISSING_VALUES = "missing_values"
    DUPLICATED_ROWS = "duplicated_rows"
    DUPLICATED_COLUMNS = "duplicated_columns"
    INVALID_DATATYPE = "invalid_datatype"
    CUSTOM = "custom"

class AnomalyStatus(StrEnum):
    FOUND = "found"
    FIXED = "fixed"
    IGNORED = "ignored"
    FAILED = "failed"

class Anomaly(BaseModel):
    id: str = str(uuid4())
    atype: AnomalyType
    title: Optional[str] = None
    description: Optional[str] = None
    status: AnomalyStatus
    severity: Severity
    column: Optional[str] = None
    row_indices: list[int] = []
    expected: Optional[Any] = None
    found: Optional[Any] = None
    occurrences: int = 1
    metadata: dict[str, Any] = {}
