# Titanic Data Cleaning & Visualization Project

A portfolio-ready Python project for cleaning, exploring, and visualizing the classic Titanic passenger dataset.

## 🎯 Objective

Clean the Titanic dataset, handle missing and duplicate records, calculate survival statistics, and create clear visualizations that reveal patterns in passenger survival.

## 🛠️ Tech Stack

- Python 3.9+
- Pandas
- Matplotlib
- Seaborn

## 📁 Project Structure

```text
Data-Cleaning-Visualization-Project/
├── data_cleaning_project.py
├── titanic.csv
├── Figure_1.png
├── requirements.txt
├── .gitignore
├── outputs/
└── README.md
```

## 🔍 What the Project Does

1. Loads the Titanic CSV dataset.
2. Reports dataset shape and missing values before cleaning.
3. Removes duplicate records.
4. Fills missing `Age`, `Fare`, and `Embarked` values using robust statistical defaults.
5. Reports the cleaned dataset status.
6. Calculates overall, gender-wise, and passenger-class survival rates.
7. Generates four visualizations:
   - Survival count
   - Survival by gender
   - Survival by passenger class
   - Age distribution by survival
8. Saves charts to the `outputs/` directory.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/ramchetankattekota/Data-Cleaning-Visualization-Project.git
cd Data-Cleaning-Visualization-Project
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python data_cleaning_project.py
```

The generated charts will be saved in `outputs/`.

## 📊 Analysis Highlights

The project focuses on questions such as:

- What percentage of passengers survived?
- How did survival differ between male and female passengers?
- How did passenger class relate to survival?
- What does the age distribution of survivors and non-survivors look like?

## 💡 Key Learning Outcomes

This project demonstrates practical skills in:

- Data loading and validation
- Missing-value treatment
- Duplicate removal
- Pandas grouping and aggregation
- Exploratory data analysis
- Statistical summaries
- Data visualization
- Writing reusable Python functions
- Organizing a portfolio project

## 🚀 Future Improvements

- Add automated tests with `pytest`
- Add a Jupyter Notebook for interactive exploration
- Add correlation and feature analysis
- Add a machine-learning survival prediction model
- Add GitHub Actions for automated quality checks

## 📄 Dataset

The project uses the Titanic passenger dataset stored locally as `titanic.csv`.

## 👤 Author

**Venkata Ram Chetan Kattekota**

GitHub: [@ramchetankattekota](https://github.com/ramchetankattekota)
