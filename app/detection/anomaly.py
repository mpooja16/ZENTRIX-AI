
"""Directional statistical anomaly detection for ZENTRIX AI."""

from app.storage.database import (
    get_detector_baseline,
    save_detector_baseline,
)

FEATURES = ["cpu_percent", "memory_percent", "disk_percent"]

BASELINE = {
    "cpu_percent": {"mean": 25.0, "std": 12.0, "critical": 95.0},
    "memory_percent": {"mean": 45.0, "std": 12.0, "critical": 95.0},
    "disk_percent": {"mean": 45.0, "std": 10.0, "critical": 97.0},
}

WARNING_THRESHOLDS = {
    "cpu_percent": 75.0,
    "memory_percent": 80.0,
    "disk_percent": 80.0,
}

ANOMALY_THRESHOLD = 2.5
WARNING_Z_SCORE = 2.0
MINIMUM_STD = 1.0


class AnomalyDetector:

    def __init__(self):
        self.baseline = {
            feature: values.copy()
            for feature, values in BASELINE.items()
        }
        self.calibrated = False
        self.calibration_samples = 0

        # Restore a previously calibrated baseline after restart.
        saved = get_detector_baseline()

        if saved:
            stored_baseline = saved["baseline"]

            if all(
                feature in stored_baseline
                and all(
                    key in stored_baseline[feature]
                    for key in ("mean", "std", "critical")
                )
                for feature in FEATURES
            ):
                self.baseline = stored_baseline
                self.calibrated = True
                self.calibration_samples = saved["samples_used"]

    def calibrate(self, healthy_samples: list[dict]) -> dict:
        """Calibrate using explicitly verified healthy telemetry."""

        if len(healthy_samples) < 5:
            raise ValueError("At least 5 healthy samples are required.")

        calibrated = {}

        for feature in FEATURES:
            values = [
                float(sample[feature])
                for sample in healthy_samples
                if sample.get(feature) is not None
            ]

            if len(values) < 5:
                raise ValueError(
                    f"Insufficient healthy samples for {feature}."
                )

            if any(not 0 <= value <= 100 for value in values):
                raise ValueError(
                    f"Invalid telemetry values for {feature}."
                )

            mean = sum(values) / len(values)

            variance = sum(
                (value - mean) ** 2 for value in values
            ) / len(values)

            std = max(variance ** 0.5, MINIMUM_STD)

            calibrated[feature] = {
                "mean": round(mean, 3),
                "std": round(std, 3),
                "critical": BASELINE[feature]["critical"],
            }

        # Persist before updating the active detector.
        save_detector_baseline(calibrated, len(healthy_samples))

        self.baseline = calibrated
        self.calibrated = True
        self.calibration_samples = len(healthy_samples)

        return {
            "status": "calibrated",
            "samples_used": len(healthy_samples),
            "baseline": self.baseline,
        }
    def is_healthy_for_calibration(self, metrics: dict) -> tuple[bool, dict]:
        """Check whether telemetry is eligible for healthy calibration."""

        detection = self.predict(metrics)

        healthy = (
            detection["severity"] == "normal"
            and not detection["critical_metrics"]
            and not detection["anomalous_metrics"]
            and not detection["warning_metrics"]
        )

        return healthy, detection

    def predict(self, metrics: dict) -> dict:
        deviations = {}
        feature_status = {}
        anomalous_metrics = []
        warning_metrics = []
        critical_metrics = []
        signals = []

        for feature in FEATURES:
            if feature not in metrics or metrics[feature] is None:
                raise ValueError(f"Missing required metric: {feature}")

            value = float(metrics[feature])

            if not 0 <= value <= 100:
                raise ValueError(
                    f"{feature} must be between 0 and 100."
                )

            reference = self.baseline[feature]

            z_score = round(
                (value - reference["mean"])
                / max(reference["std"], MINIMUM_STD),
                3,
            )

            deviations[feature] = z_score

            critical = value >= reference["critical"]
            threshold_warning = value >= WARNING_THRESHOLDS[feature]
            statistical_anomaly = z_score >= ANOMALY_THRESHOLD
            statistical_warning = z_score >= WARNING_Z_SCORE

            if critical:
                status = "critical"
                critical_metrics.append(feature)

            elif threshold_warning or statistical_anomaly:
                status = "anomaly"
                anomalous_metrics.append(feature)

            elif statistical_warning:
                status = "warning"
                warning_metrics.append(feature)

            else:
                status = "normal"

            feature_status[feature] = {
                "value": round(value, 2),
                "baseline_mean": round(reference["mean"], 2),
                "z_score": z_score,
                "status": status,
            }

            if status != "normal":
                signals.append(
                    f"{feature} resource utilisation status: {status}."
                )

        anomaly_score = max(
            max(0.0, score) for score in deviations.values()
        )

        is_anomaly = bool(anomalous_metrics or critical_metrics)

        if critical_metrics:
            severity = "critical"
        elif is_anomaly or warning_metrics:
            severity = "warning"
        else:
            severity = "normal"

        return {
            "is_anomaly": is_anomaly,
            "anomaly_score": round(anomaly_score, 3),
            "model": "DirectionalStatisticalAnomalyDetector",
            "baseline_type": (
                "calibrated" if self.calibrated
                else "initial_reference_values"
            ),
            "calibration_samples": self.calibration_samples,
            "features": FEATURES,
            "deviations": deviations,
            "critical_metrics": critical_metrics,
            "anomalous_metrics": anomalous_metrics,
            "warning_metrics": warning_metrics,
            "feature_status": feature_status,
            "severity": severity,
            "signals": signals,
        }
