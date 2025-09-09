# config.py

# Paths
DATA_PATH = "data/sample_trips.csv"   # tumhari CSV file ka location
MODEL_PATH = "models/lstm_autoencoder.pth"  # agar ML model use karna ho future me

# Rule-based thresholds
COMM_GAP_THRESHOLD = 600        # 600 sec = 10 min, silent/missing detection
DWELL_TIME_THRESHOLD = 1800     # 1800 sec = 30 min, long inactivity detection
DEVIATION_DISTANCE_THRESHOLD = 200  # meters from planned route
LOW_BATTERY_THRESHOLD = 20      # percent
HIGH_HEART_RATE_THRESHOLD = 140 # bpm

# Risk scoring weights (simple version)
WEIGHT_RULE = 0.6
WEIGHT_ML = 0.4

# Alerting
ALERT_SCORE_THRESHOLD = 0.7     # 0–1 scale
ALERT_API_URL = "http://localhost:8000/alerts"   # agar dashboard ko bhejna ho

# Debug / Logs
ENABLE_DEBUG = True
