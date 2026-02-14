print("SCRIPT STARTED")

import os
import sys
import traceback
import pandas as pd
import joblib
from datetime import datetime

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error


def main():
    try:
        print("MAIN STARTED")

        # Paths
        DATA_PATH = "data/train.csv"
        MODEL_DIR = "models"

        os.makedirs(MODEL_DIR, exist_ok=True)

        print("Loading data...")
        df = pd.read_csv(DATA_PATH)
        print("Data shape:", df.shape)

        if "Sales" not in df.columns:
            raise ValueError("Sales column not found in dataset")

        X = df.drop(columns=["Sales"])
        y = df["Sales"]

        num_cols = X.select_dtypes(include=["int64", "float64"]).columns
        cat_cols = X.select_dtypes(include=["object"]).columns

        print("Numerical columns:", list(num_cols))
        print("Categorical columns:", list(cat_cols))

        preprocessor = ColumnTransformer(
            transformers=[
                ("num", StandardScaler(), num_cols),
                ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            ]
        )

        model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        )

        pipeline = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                ("model", model),
            ]
        )

        print("Training model...")
        pipeline.fit(X, y)

        preds = pipeline.predict(X)
        rmse = mean_squared_error(y, preds, squared=False)
        print("Training RMSE:", rmse)

        model_path = f"{MODEL_DIR}/model.pkl"
        joblib.dump(pipeline, model_path)

        print("Model saved to:", model_path)
        print("PIPELINE COMPLETED SUCCESSFULLY")

    except Exception as e:
        print("PIPELINE FAILED")
        traceback.print_exc()
        sys.exit(1)



if _name_ == "_main_":
    main()