import pandas as pd
from src.data import clean


def test_clean_removes_missing_and_duplicates():
    data = pd.DataFrame({"x": [1, None, 1, 3]})
    result = clean(data)

    assert len(result) == 2
    assert result["x"].tolist() == [1, 3]
    assert result.index.tolist() == [0, 1]


def test_clean_resets_index():
    data = pd.DataFrame({"x": [5, 10]}, index=[4, 8])
    result = clean(data)

    assert result["x"].tolist() == [5, 10]
    assert result.index.tolist() == [0, 1]
