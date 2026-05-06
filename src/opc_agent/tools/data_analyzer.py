from pathlib import Path



import pandas as pd

import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor, IsolationForest



from src.opc_agent.schemas.report import EngineeringReport

from src.opc_agent.config import REPORT_DIR





def analyze_process_data(csv_path: str, target_col: str = "yield") -> EngineeringReport:

    csv_path = Path(csv_path)

    df = pd.read_csv(csv_path)



    numeric_df = df.select_dtypes(include=["number"])



    if target_col not in numeric_df.columns:

        return EngineeringReport(

            task_type="process_data_analysis",

            summary=f"Target column '{target_col}' was not found.",

            evidence=[f"Available numeric columns: {list(numeric_df.columns)}"],

            analysis="Cannot perform yield-based analysis without the target column.",

            recommendations=["Check the CSV column name or pass a valid target_col."],

            confidence="high",

            limitations="No analysis was performed."

        )



    corr = numeric_df.corr()[target_col].sort_values(ascending=False)



    X = numeric_df.drop(columns=[target_col])

    y = numeric_df[target_col]



    rf = RandomForestRegressor(

        n_estimators=100,

        random_state=42

    )

    rf.fit(X, y)



    feature_importance = pd.Series(

        rf.feature_importances_,

        index=X.columns

    ).sort_values(ascending=False)



    detector = IsolationForest(

        contamination=0.1,

        random_state=42

    )

    outlier_labels = detector.fit_predict(X)

    outlier_indices = df.index[outlier_labels == -1].tolist()



    REPORT_DIR.mkdir(parents=True, exist_ok=True)



    corr_plot_path = REPORT_DIR / "yield_correlation.png"

    feature_plot_path = REPORT_DIR / "feature_importance.png"



    corr.drop(labels=[target_col], errors="ignore").plot(kind="bar", title="Correlation with Yield")

    plt.tight_layout()

    plt.savefig(corr_plot_path)

    plt.close()



    feature_importance.plot(kind="bar", title="Feature Importance for Yield Prediction")

    plt.tight_layout()

    plt.savefig(feature_plot_path)

    plt.close()



    analysis = f"""

Dataset rows: {len(df)}

Dataset columns: {len(df.columns)}



Correlation with target:

{corr.to_string()}



Feature importance:

{feature_importance.to_string()}



Abnormal wafer candidate indices:

{outlier_indices}



Engineering interpretation:

Features with high absolute correlation or high feature importance should be investigated as possible contributors to yield variation. In this synthetic semiconductor-like dataset, defect_count, CD_error, and overlay_error are expected to be important yield-related indicators.

"""



    return EngineeringReport(

        task_type="process_data_analysis",

        summary="Analyzed semiconductor-like wafer process data.",

        evidence=[

            f"CSV file: {csv_path}",

            f"Rows: {len(df)}",

            f"Columns: {len(df.columns)}",

            f"Correlation plot: {corr_plot_path}",

            f"Feature importance plot: {feature_plot_path}"

        ],

        analysis=analysis,

        recommendations=[

            "Inspect high-importance features as potential root causes of yield loss.",

            "Review abnormal wafer candidates.",

            "Use correlation and feature importance together rather than relying on only one metric."

        ],

        confidence="medium",

        limitations="The current dataset is synthetic and intended for demonstration."

    )
