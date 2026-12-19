"""Lightweight statistical anomaly detector without NumPy or Scikit-learn."""

FEATURES = ["cpu_percent", "memory_percent", "disk_percent"]

# Initial reference values for development.
# These should later be calibrated using real healthy system telemetry.
BASELINE = {
    "cpu_percent": {"mean": 25.0, "std": 12.0, "critical": 85.0},
    "memory_percent": {"mean": 45.0, "std": 12.0, "critical": 90.0},
    "disk_percent": {"mean": 45.0, "std": 10.0, "critical": 90.0},
}


class AnomalyDetector:
    def __init__(self):
        self.baseline = BASELINE

    def predict(self, metrics: dict) -> dict:
        deviations = {}
        critical_metrics = []

        for feature in FEATURES:
            value = float(metrics[feature])
            reference = self.baseline[feature]

            z_score = abs(value - reference["mean"]) / reference["std"]
            deviations[feature] = round(z_score, 3)

            if value >= reference["critical"]:
                critical_metrics.append(feature)

        anomaly_score = max(deviations.values())

        is_anomaly = (
            anomaly_score >= 2.5
            or len(critical_metrics) > 0
        )

        return {
            "is_anomaly": is_anomaly,
            "anomaly_score": round(anomaly_score, 3),
            "model": "StatisticalAnomalyDetector",
            "baseline_type": "initial_reference_values",
            "features": FEATURES,
            "deviations": deviations,
            "critical_metrics": critical_metrics,
        }