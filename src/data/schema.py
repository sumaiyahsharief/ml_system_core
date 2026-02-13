from pydantic import BaseModel, Field, ValidationError
from typing import List, Dict, Any, cast
import pandas as pd

from src.utils.logger import get_logger

log = get_logger("schema")


class SampleRow(BaseModel):
    id: int = Field(gt=0)
    value: float


def validate_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    valid_rows: List[Dict[str, Any]] = []
    errors: List[int] = []

    for i, row in df.iterrows():
        try:
            data = cast(Dict[str, Any], row.to_dict())
            obj = SampleRow(**data)
            valid_rows.append(obj.model_dump())
        except ValidationError as e:
            log.error(f"row {i} failed validation: {e}")
            errors.append(hash(i))

    log.info(f"valid rows={len(valid_rows)} invalid rows={len(errors)}")

    if not valid_rows:
        raise ValueError("no valid rows")

    return pd.DataFrame(valid_rows)
