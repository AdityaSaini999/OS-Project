import pandas as pd
from sklearn.ensemble import IsolationForest

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.05, random_state=42)

    def detect_anomalies(self, process_list):
        if not process_list:
            return process_list

        df = pd.DataFrame(process_list)
        features = df[["cpu_percent", "memory_percent"]].fillna(0)
        prediction = self.model.fit_predict(features)

        for idx, process in enumerate(process_list):
            if prediction[idx] == -1:
                process["is_anomaly"] = True
            else:
                process["is_anomaly"] = False

        return process_list