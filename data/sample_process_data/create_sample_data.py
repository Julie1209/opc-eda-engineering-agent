import pandas as pd

import numpy as np



np.random.seed(42)



n = 120



dose = np.random.normal(20, 0.8, n)

focus = np.random.normal(0, 0.05, n)



cd_error = np.abs(dose - 20) * 2.0 + np.random.normal(0, 0.4, n)

overlay_error = np.abs(focus) * 50.0 + np.random.normal(0, 0.5, n)

defect_count = cd_error * 8.0 + overlay_error * 5.0 + np.random.normal(0, 3, n)



yield_value = (

    0.98

    - 0.01 * cd_error

    - 0.008 * overlay_error

    - 0.001 * defect_count

    + np.random.normal(0, 0.01, n)

)



yield_value = np.clip(yield_value, 0.60, 1.00)



df = pd.DataFrame({

    "wafer_id": [f"W{i:03d}" for i in range(n)],

    "dose": dose,

    "focus": focus,

    "CD_error": cd_error,

    "overlay_error": overlay_error,

    "defect_count": defect_count,

    "yield": yield_value

})



df.to_csv("data/sample_process_data/wafer_process_data.csv", index=False)



print("Created data/sample_process_data/wafer_process_data.csv")
