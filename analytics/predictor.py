import pandas as pd
import numpy as np


class PlacementPredictor:

    @staticmethod
    def calculate(df):

        df = df.copy()

        # -----------------------------
        # Missing values
        # -----------------------------

        df["cgpa"] = df["cgpa"].fillna(0)
        df["attendance"] = df["attendance"].fillna(0)
        df["backlogs"] = df["backlogs"].fillna(0)

        # -----------------------------
        # Normalize Scores
        # -----------------------------

        cgpa_score = (df["cgpa"] / 10) * 50

        attendance_score = (df["attendance"] / 100) * 30

        backlog_penalty = df["backlogs"] * 10

        score = cgpa_score + attendance_score - backlog_penalty

        score = score.clip(0, 100)

        df["placement_score"] = score.round(2)

        # -----------------------------
        # Readiness
        # -----------------------------

        conditions = [

            score >= 80,

            score >= 60,

            score >= 40,

            score < 40

        ]

        values = [

            "High",

            "Medium",

            "Average",

            "Low"

        ]

        df["placement_readiness"] = np.select(
            conditions,
            values,
            default="Low"
        )

        return df