import pandas as pd
from sklearn.ensemble import IsolationForest
import logging
import json

def detect_anomalies(logs_path: str) -> list:
    """Parses API logs and detects anomalies using Isolation Forest."""
    logging.info(f"Parsing and analyzing logs from: {logs_path}")
    try:
        if logs_path.endswith('.json'):
            df = pd.read_json(logs_path, orient='records')
        elif logs_path.endswith('.csv'):
            df = pd.read_csv(logs_path)
        else:
            # Assume json array
            with open(logs_path, 'r') as f:
                data = json.load(f)
            df = pd.DataFrame(data)

        if df.empty:
            logging.warning("Log file is empty.")
            return []

        # Feature engineering: We need numerical features.
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if not numeric_cols:
            logging.warning("No numeric columns found for anomaly detection.")
            return []
            
        # Handle missing values
        df[numeric_cols] = df[numeric_cols].fillna(0)

        # Isolation forest
        clf = IsolationForest(contamination=0.25, random_state=42)
        df['anomaly_score'] = clf.fit_predict(df[numeric_cols])
        
        # -1 indicates anomaly
        anomalies_df = df[df['anomaly_score'] == -1]
        
        # Convert anomalies back to list of dicts
        anomalies_df = anomalies_df.drop(columns=['anomaly_score'])
        
        return anomalies_df.to_dict(orient='records')
        
    except Exception as e:
        logging.error(f"Error in anomaly detection: {e}")
        return []
