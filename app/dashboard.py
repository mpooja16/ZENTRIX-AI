
"""ZENTRIX AI - Intelligent System Monitoring Dashboard."""

import os
import requests
import streamlit as st

API_URL = os.getenv(
    "ZENTRIX_API_URL",
    "http://127.0.0.1:8001"
)

st.set_page_config(
    page_title="ZENTRIX AI",
    page_icon="🛡️",
    layout="wide"
)


def api_get(endpoint):
    response = requests.get(
        f"{API_URL}{endpoint}",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def api_post(endpoint):
    response = requests.post(
        f"{API_URL}{endpoint}",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def show_metric(label, value):
    st.metric(label, f"{value:.1f}%")


st.title("🛡️ ZENTRIX AI")
st.caption(
    "Live monitoring • Anomaly detection • "
    "Root cause analysis • Trend estimation • Safe recovery planning"
)

# --------------------------------------------------
# API CONNECTION
# --------------------------------------------------

try:
    health = api_get("/health")
    st.success(f"API status: {health['status']}")
except requests.RequestException as exc:
    st.error("Cannot connect to ZENTRIX API.")
    st.write("API URL:", API_URL)
    st.exception(exc)
    st.stop()

# --------------------------------------------------
# CURRENT METRICS
# --------------------------------------------------

st.header("Current Host Metrics")

try:
    metrics = api_get("/metrics/current")

    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric("CPU", metrics["cpu_percent"])

    with col2:
        show_metric("Memory", metrics["memory_percent"])

    with col3:
        show_metric("Disk", metrics["disk_percent"])

    st.caption(f"Snapshot: {metrics.get('timestamp', 'N/A')}")

except requests.RequestException as exc:
    st.error(f"Unable to retrieve metrics: {exc}")

st.divider()

# --------------------------------------------------
# RUN SYSTEM ANALYSIS
# --------------------------------------------------

st.header("System Analysis")

if st.button("🔍 Run System Analysis", type="primary"):
    try:
        with st.spinner("Analysing system resources..."):
            result = api_post("/incidents/analyze")

        st.session_state["latest_analysis"] = result
        st.success(
            f"Analysis completed. Incident #{result.get('incident_id', 'N/A')}"
        )

    except requests.RequestException as exc:
        st.error(f"Analysis failed: {exc}")

# --------------------------------------------------
# LATEST ANALYSIS AND RCA
# --------------------------------------------------

result = st.session_state.get("latest_analysis")

if result:
    st.divider()
    st.header("Latest Analysis")

    diagnosis = result.get("diagnosis", {})
    detection = result.get("detection", {})
    trend = result.get("trend", {})
    recovery = result.get("recovery", {})

    st.subheader(
        f"Incident #{result.get('incident_id', 'N/A')}"
    )

    severity = diagnosis.get("severity", "unknown").upper()

    if severity == "CRITICAL":
        st.error(f"Incident severity: {severity}")
    elif severity == "WARNING":
        st.warning(f"Incident severity: {severity}")
    else:
        st.success(f"Incident severity: {severity}")

    # RCA primary cause
    st.subheader("🧠 Root Cause Analysis")

    rca1, rca2 = st.columns(2)

    with rca1:
        st.metric(
            "Primary Root Cause",
            diagnosis.get("primary_cause", "Not identified")
        )

    with rca2:
        st.metric(
            "RCA Contribution Score",
            f"{diagnosis.get('confidence_score', 0):.2f}%"
        )

    st.caption(
        "Contribution score is a heuristic ranking, "
        "not a calibrated probability."
    )

    # Probable causes
    st.markdown("**Probable Causes**")

    for cause in diagnosis.get("probable_causes", []):
        st.write(f"• {cause}")

    # Contributing factors
    st.subheader("Contributing Factors")

    factors = diagnosis.get("contributing_factors", {})

    if factors:
        for name, data in factors.items():
            with st.expander(name.replace("_", " ").title()):
                st.json(data)

    # Evidence Correlation Intelligence
    st.divider()
    st.subheader("🔗 Evidence Correlation Intelligence")

    correlation = diagnosis.get("evidence_correlation", {})

    correlation_status = correlation.get("status", "unavailable")
    correlation_count = correlation.get("correlation_count", 0)
    correlations = correlation.get("correlations", [])

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Correlation Status", correlation_status.upper())

    with col2:
        st.metric("Relationships Detected", correlation_count)

    if correlations:
        for index, item in enumerate(correlations, start=1):
            with st.expander(
                f"Correlation {index}: "
                + " + ".join(item.get("signals", [])),
                expanded=True,
            ):
                st.write("**Observation**")
                st.write(item.get("observation", "Not available"))

                st.write("**Investigation Recommendation**")
                st.info(item.get("investigation", "Not available"))

                st.caption(
                    "Relationship: "
                    + item.get("relationship", "unknown")
                )
    else:
        st.success("No cross-layer correlations detected.")

    st.caption(correlation.get("method", "Correlation method unavailable."))

    # Anomaly detection
    st.subheader("Anomaly Detection")

    # Application Log Intelligence
    st.divider()
    st.subheader("📋 Application Log Intelligence")

    application_logs = result.get("application_logs", {})
    log_collection = application_logs.get("collection", {})
    log_analysis = application_logs.get("analysis", {})

    if log_collection.get("status") == "success":
        log_col1, log_col2, log_col3 = st.columns(3)

        with log_col1:
            st.metric(
                "Total Log Events",
                log_analysis.get("total_events", 0)
            )

        with log_col2:
            st.metric(
                "Errors",
                log_analysis.get("error_count", 0)
            )

        with log_col3:
            st.metric(
                "Warnings",
                log_analysis.get("warning_count", 0)
            )

        st.write(
            "**Log File:**",
            log_collection.get("file_name", "Unknown")
        )

        st.write(
            "**Log Severity:**",
            log_analysis.get("severity", "unknown").upper()
        )

        st.markdown("**Detected Errors**")
        errors = log_analysis.get("errors", [])

        if errors:
            for error in errors:
                st.error(error)
        else:
            st.success("No application errors detected.")

        st.markdown("**Detected Warnings**")
        warnings = log_analysis.get("warnings", [])

        if warnings:
            for warning in warnings:
                st.warning(warning)
        else:
            st.success("No application warnings detected.")

        st.markdown("**Recurring Errors**")
        recurring = log_analysis.get("recurring_errors", [])

        if recurring:
            for item in recurring:
                st.write(
                    f"• {item['message']} "
                    f"(Repeated {item['count']} times)"
                )
        else:
            st.write("No recurring errors found.")

        st.caption(
            log_analysis.get(
                "method",
                "Application log analysis method unavailable."
            )
        )

    else:
        st.warning(
            log_collection.get(
                "message",
                "Application log data is unavailable."
            )
        )
    # Anomaly Detection
    st.divider()
    st.subheader("🔍 Anomaly Detection")

    is_anomaly = detection.get("is_anomaly", False)
    anomaly_score = detection.get("anomaly_score", 0)

    col1, col2 = st.columns(2)

    with col1:
        if is_anomaly:
            st.error("Anomalous Behaviour Detected")
        else:
            st.success("No Anomaly Detected")

    with col2:
        st.metric("Anomaly Score", f"{anomaly_score}")

    st.caption(
        detection.get(
            "method",
            "Anomaly detection method information unavailable."
        )
    )

    with st.expander("View Detection Evidence"):
        st.json(detection)
        
    # Trend
    st.subheader("Recent Trend Analysis")

    risk = trend.get("risk_level", "unknown").upper()

    if risk in ("HIGH", "WARNING"):
        st.warning(f"Trend risk: {risk}")
    elif risk == "LOW":
        st.success(f"Trend risk: {risk}")
    else:
        st.info(f"Trend risk: {risk}")

    st.write(trend.get("message", "No trend information available."))

    st.json(trend)

    # Historical Incident Intelligence
    st.divider()
    st.subheader("📚 Historical Incident Intelligence")

    historical = result.get("historical_comparison", {})

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Historical Incidents Analysed",
            historical.get("historical_incidents_analyzed", 0),
        )

    with col2:
        st.metric(
            "Similar Incidents",
            historical.get("similar_incident_count", 0),
        )

    with col3:
        st.metric(
            "Comparison Status",
            historical.get("status", "unavailable"),
        )

    st.write(
        "**Current Root Cause:**",
        historical.get("current_primary_cause", "Unknown"),
    )

    similar = historical.get("similar_incidents", [])

    if similar:
        st.markdown("**Similar Previous Incidents**")

        for item in similar:
            with st.expander(
                f"Incident #{item.get('incident_id', 'N/A')} "
                f"— {item.get('primary_cause', 'Unknown')}"
            ):
                st.write("**Timestamp:**", item.get("timestamp", "N/A"))
                st.write("**Severity:**", item.get("severity", "Unknown"))

                matching_errors = item.get("matching_errors", [])

                if matching_errors:
                    st.write("**Matching Application Errors:**")
                    for error in matching_errors:
                        st.write(f"• {error}")
                else:
                    st.write("No matching recurring errors.")

    else:
        st.info("No similar historical incidents found.")

    with st.expander("Recurring Historical Patterns"):
        st.write("**Recurring Root Causes**")
        st.json(historical.get("recurring_causes", {}))

        st.write("**Recurring Application Errors**")
        st.json(historical.get("recurring_errors", {}))

    st.caption(
        historical.get("method", "Historical comparison method unavailable.")
    )

    # Recovery recommendation
    st.subheader("🛠️ Recovery Recommendation")

    st.info(
        diagnosis.get(
            "recovery_recommendation",
            "No recommendation available."
        )
    )

    st.write("Recovery plan:")
    st.json(recovery)

    st.caption(
        "Recovery is approval-gated planning only. "
        "No process, service or machine setting is changed."
    )

    # Diagnostic evidence
    with st.expander("Complete Diagnostic Evidence"):
        st.json(diagnosis.get("evidence", {}))

    with st.expander("Diagnosis Limitations"):
        st.write(diagnosis.get("limitations", "Not specified."))

# --------------------------------------------------
# RECENT TREND
# --------------------------------------------------

st.divider()
st.header("📈 Recent Telemetry Trend")

try:
    current_trend = api_get("/trends/current")

    risk = current_trend.get("risk_level", "unknown").upper()

    if risk == "HIGH":
        st.error(f"⚠️ System Risk: {risk}")
    elif risk == "WARNING":
        st.warning(f"System Risk: {risk}")
    elif risk == "LOW":
        st.success(f"System Risk: {risk}")
    else:
        st.info(f"System Risk: {risk}")

    if current_trend.get("status") == "insufficient_data":
        st.info("More telemetry samples are required.")
    else:
        st.write(current_trend.get("message", "Trend available."))

        trend_metrics = current_trend.get("metrics", {})

        metric_columns = st.columns(3)

        metric_names = [
            ("cpu_percent", "CPU"),
            ("memory_percent", "Memory"),
            ("disk_percent", "Disk"),
        ]

        for column, (key, label) in zip(metric_columns, metric_names):
            data = trend_metrics.get(key, {})

            latest = data.get("latest_value")
            change = data.get("change_percentage_points")
            direction = data.get("direction", "unknown")
            threshold = data.get("threshold_status", "unknown")

            with column:
                if latest is not None:
                    st.metric(
                        label,
                        f"{latest:.1f}%",
                        delta=(
                            f"{change:+.1f} pp"
                            if change is not None else None
                        ),
                    )

                st.caption(
                    f"Direction: {direction.title()} | "
                    f"Threshold: {threshold.title()}"
                )

except requests.RequestException as exc:
    st.warning(f"Trend information unavailable: {exc}")


# --------------------------------------------------
# INCIDENT HISTORY
# --------------------------------------------------

st.divider()
st.header("📚 Recent Incident History")

try:
    history = api_get("/incidents")
    incidents = history.get("items", [])

    if incidents:
        st.caption(f"Total incidents displayed: {len(incidents)}")

        table_data = []

        for incident in incidents:
            table_data.append({
                "Incident ID": incident.get(
                    "incident_id", incident.get("id", "N/A")
                ),
                "Severity": incident.get("severity", "Unknown").upper(),
                "Timestamp": incident.get("timestamp", "N/A"),
                "Primary Cause": incident.get(
                    "primary_cause", "See details"
                ),
            })

        st.dataframe(
            table_data,
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("**Incident Details & Recovery Verification**")

        for incident in incidents[:5]:
            incident_id = incident.get(
                "incident_id", incident.get("id", "N/A")
            )

            with st.expander(f"Incident #{incident_id}"):
                st.json(incident)

                if incident_id != "N/A":
                    if st.button(
                        "Verify Current Recovery Status",
                        key=f"verify_{incident_id}",
                    ):
                        try:
                            verification = api_get(
                                f"/recovery/verify/{incident_id}"
                            )
                            st.json(verification)
                        except requests.RequestException as exc:
                            st.error(str(exc))

    else:
        st.info("No incidents recorded yet.")

except requests.RequestException as exc:
    st.warning(f"Unable to load incident history: {exc}")
# --------------------------------------------------
# APPROVED TEST SERVICE RECOVERY
# --------------------------------------------------

st.header("🛡️ Controlled Recovery Execution")

st.warning(
    "This action restarts only the isolated ZENTRIX test service "
    "on localhost:8010. It does not restart the ZENTRIX API "
    "or other system processes."
)

if st.button("🔄 Approve & Restart Test Service"):
    try:
        with st.spinner("Restarting and verifying test service..."):
            response = requests.post(
                f"{API_URL}/recovery/execute-test-service",
                json={"operator_confirmed": True},
                timeout=25,
            )
            response.raise_for_status()
            recovery_result = response.json()

        if recovery_result.get("status") == "restarted_and_verified":
            st.success(recovery_result["message"])
        else:
            st.warning(recovery_result)

    except requests.RequestException as exc:
        st.error(f"Recovery execution failed: {exc}")

st.divider()

st.caption(
    "ZENTRIX AI | Research Prototype | "
    "Explainable monitoring and incident diagnosis"
)
