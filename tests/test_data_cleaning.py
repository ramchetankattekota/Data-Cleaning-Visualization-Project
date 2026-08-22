import pandas as pd

from data_cleaning_project import clean_data


def test_clean_data_removes_duplicates_and_fills_missing_values():
    df = pd.DataFrame(
        {
            "Age": [20, None, 20],
            "Embarked": ["S", None, "S"],
            "Fare": [10.0, None, 10.0],
            "Survived": [1, 0, 1],
            "Sex": ["female", "male", "female"],
            "Pclass": [1, 3, 1],
        }
    )

    cleaned = clean_data(df)

    assert len(cleaned) == 2
    assert cleaned["Age"].isna().sum() == 0
    assert cleaned["Embarked"].isna().sum() == 0
    assert cleaned["Fare"].isna().sum() == 0


def test_clean_data_does_not_mutate_original_dataframe():
    df = pd.DataFrame({"Age": [20, None]})
    original = df.copy(deep=True)

    clean_data(df)

    pd.testing.assert_frame_equal(df, original)
