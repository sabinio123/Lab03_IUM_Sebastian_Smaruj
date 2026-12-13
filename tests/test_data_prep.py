import pandas as pd
import pytest
from data_prep import split_data


def sample_df():
    # 20 rekordów, po 10 dla każdej z dwóch klas
    return pd.DataFrame({
        "feature": list(range(20)),
        "target": [0] * 10 + [1] * 10
    })


def test_split_sizes():
    df = sample_df()
    X_train, X_test, y_train, y_test = split_data(df, test_size=0.2, seed=42)
    assert len(X_test) == 4
    assert len(X_train) == 16


def test_split_total_size():
    df = sample_df()
    X_train, X_test, y_train, y_test = split_data(df, test_size=0.25, seed=42)
    assert len(X_train) + len(X_test) == len(df)
    assert len(y_train) + len(y_test) == len(df)


def test_empty_dataframe_raises_error():
    with pytest.raises(ValueError):
        split_data(pd.DataFrame(), test_size=0.2, seed=42)


def test_invalid_test_size_raises_error():
    with pytest.raises(ValueError):
        split_data(sample_df(), test_size=1.5, seed=42)
