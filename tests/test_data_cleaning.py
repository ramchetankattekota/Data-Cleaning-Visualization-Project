import pandas as pd

from data_cleaning_project import clean_data


def make_valid_dataframe():
    return pd.DataFrame(
        {
            "Age": [20, None],
            "Embarked": ["S", None],
            "Fare": [10.0, None],
            "Survived": [1, 0],
            "Sex": ["female", "male"],
            "Pclass": [1, 3],
        }
    )


def test_clean_data_removes_duplicates_and_fills_missing_values():
    df = pd.concat([make_valid_dataframe(), make_valid_dataframe().iloc[[0]]], ignore_index=True)

    cleaned = clean_data(df)

    assert len(cleaned) == 2
    assert cleaned["Age"].isna().sum() == 0
    assert cleaned["Embarked"].isna().sum() == 0
    assert cleaned["Fare"].isna().sum() == 0


def test_clean_data_does_not_mutate_original_dataframe():
    df = make_valid_dataframe()
    original = df.copy(deep=True)

    clean_data(df)

    pd.testing.assert_frame_equal(df, original)


def test_clean_data_rejects_missing_required_columns():
    df = pd.DataFrame({"Age": [20, None]})

    try:
        clean_data(df)
    except ValueError as exc:
        assert "required columns" in str(exc)
    else:
        raise AssertionError("Expected ValueError for missing required columns")
