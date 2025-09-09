import csv, time

def get_stream():
    with open("data/sample_trips.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield {
                "id": row["id"],
                "lat": float(row["lat"]),
                "lon": float(row["lon"]),
                "timestamp": row["timestamp"],
                "heart_rate": int(row["heart_rate"]),
                "battery": int(row["battery"])
            }
            time.sleep(1)  # simulate real-time
