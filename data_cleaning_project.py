"""Titanic data cleaning, analysis, and visualization."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "titanic.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
REQUIRED_COLUMNS = {"Age", "Embarked", "Fare", "Survived", "Sex", "Pclass"}


def load_data(path: Path) -> pd.DataFrame:
    """Load the Titanic dataset with a clear error for a missing file."""
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    return pd.read_csv(path)


def validate_data(df: pd.DataFrame) -> None:
    """Validate columns required by the cleaning and analysis pipeline."""
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean missing values and duplicate records without mutating the input."""
    validate_data(df)
    cleaned = df.copy().drop_duplicates().reset_index(drop=True)
    cleaned["Age"] = cleaned["Age"].fillna(cleaned["Age"].median())
    cleaned["Embarked"] = cleaned["Embarked"].fillna(cleaned["Embarked"].mode().iloc[0])
    cleaned["Fare"] = cleaned["Fare"].fillna(cleaned["Fare"].median())
    return cleaned


def save_visualizations(df: pd.DataFrame, output_dir: Path) -> None:
    """Create and save portfolio-ready survival visualizations."""
    output_dir.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")

    plots = [
        ("survival_count.png", "Survival Count", "Survived", "Passengers", lambda ax: sns.countplot(data=df, x="Survived", ax=ax)),
        ("survival_by_gender.png", "Survival by Gender", "Gender", "Passengers", lambda ax: sns.countplot(data=df, x="Sex", hue="Survived", ax=ax)),
        ("survival_by_class.png", "Survival by Passenger Class", "Passenger Class", "Passengers", lambda ax: sns.countplot(data=df, x="Pclass", hue="Survived", ax=ax)),
    ]
    for filename, title, xlabel, ylabel, plotter in plots:
        fig, ax = plt.subplots(figsize=(7, 5))
        plotter(ax)
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        if "hue" in filename:
            ax.legend(title="Survived", labels=["No", "Yes"])
        fig.tight_layout()
        fig.savefig(output_dir / filename, dpi=150)
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x="Age", hue="Survived", bins=20, kde=True, ax=ax)
    ax.set_title("Age Distribution by Survival")
    ax.set_xlabel("Age")
    ax.set_ylabel("Passengers")
    fig.tight_layout()
    fig.savefig(output_dir / "age_distribution.png", dpi=150)
    plt.close(fig)


def print_summary(df: pd.DataFrame) -> None:
    """Print useful analysis metrics."""
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Overall survival rate: {df['Survived'].mean() * 100:.2f}%")
    print("\nSurvival by gender (%):")
    print((df.groupby("Sex")["Survived"].mean() * 100).round(2).sort_values(ascending=False))
    print("\nSurvival by passenger class (%):")
    print((df.groupby("Pclass")["Survived"].mean() * 100).round(2))


def main() -> None:
    df = load_data(DATA_PATH)
    print(f"Original shape: {df.shape}")
    print("\nMissing values before cleaning:")
    print(df.isna().sum())
    cleaned = clean_data(df)
    print(f"\nCleaned shape: {cleaned.shape}")
    print("\nMissing values after cleaning:")
    print(cleaned.isna().sum())
    print_summary(cleaned)
    save_visualizations(cleaned, OUTPUT_DIR)
    print(f"\nVisualizations saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
