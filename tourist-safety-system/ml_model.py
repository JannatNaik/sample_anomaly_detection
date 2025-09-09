import random

def anomaly_score(ping):
    """
    Dummy anomaly scorer.
    For now: returns a random score between 0 and 1.
    Later: replace with ML model (IsolationForest, LSTM, etc.)
    """
    # Example: if battery is low or heart rate abnormal → higher score
    if ping["battery"] < 15 or ping["heart_rate"] > 150:
        return 0.9
    return random.uniform(0, 0.4)  # normal cases
