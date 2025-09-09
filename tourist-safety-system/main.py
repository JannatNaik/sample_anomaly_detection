from ingestion import get_stream
from rule_engine import check_rules
from ml_model import anomaly_score
from alerting import send_alert

for ping in get_stream():
    # 1. Rule check
    rule_alert = check_rules(ping)
    if rule_alert:
        send_alert(rule_alert)
        continue

    # 2. ML anomaly score
    score = anomaly_score(ping)
    if score > 0.8:
        alert = {
            "tourist_id": ping["id"],
            "type": "ML_ANOMALY",
            "confidence": round(score, 2),
            "location": (ping["lat"], ping["lon"])
        }
        send_alert(alert)
