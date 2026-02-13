import pandas as pd
import pytest

from src.data.schema import validate_dataframe


def test_validation_filters_bad_rows():
    df = pd.DataFrame({
        "id": [1, -1],
        "value": [10, 20]
    })

    clean = validate_dataframe(df)
    assert len(clean) == 1


def test_validation_all_bad():
    df = pd.DataFrame({
        "id": [-1, -2],
        "value": [10, 20]
    })

    with pytest.raises(ValueError):
        validate_dataframe(df)
