"""
Feature Engineering Utilities
----------------------------
Task 2.1 Requirement:
- Extract date-based features
- Handle missing values
- Create weekend indicators
"""

import pandas as pd


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # Convert Date column
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])

        df["Year"] = df["Date"].dt.year
        df["Month"] = df["Date"].dt.month
        df["Day"] = df["Date"].dt.day
        df["WeekOfYear"] = df["Date"].dt.isocalendar().week.astype(int)

    # Weekend indicator
    if "DayOfWeek" in df.columns:
        df["IsWeekend"] = df["DayOfWeek"].isin([6, 7]).astype(int)

    # Missing values handling
    if "CompetitionDistance" in df.columns:
        df["CompetitionDistance"] = df["CompetitionDistance"].fillna(
            df["CompetitionDistance"].median()
        )

    if "Open" in df.columns:
        df["Open"] = df["Open"].fillna(1)

    # Fill remaining missing values
    df.fillna(0, inplace=True)

    return df
