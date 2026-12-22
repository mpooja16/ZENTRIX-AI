# ZENTRIX AI – Test Plan

## 1. Testing Objectives

The purpose of testing is to verify the functional correctness, reliability and safety of ZENTRIX AI components.

Testing covers:

- Host resource monitoring.
- Statistical anomaly detection.
- Root cause diagnosis.
- Application log analysis.
- Incident storage and retrieval.
- Trend estimation.
- Recovery planning.
- Operator approval validation.
- Controlled test-service recovery.
- Recovery health verification.

## 2. Testing Environment

| Component | Environment |
|---|---|
| Operating System | Windows 10/11 |
| Programming Language | Python 3.12 |
| Backend | FastAPI |
| Dashboard | Streamlit |
| Database | SQLite |
| Test Framework | pytest |
| Monitoring | psutil |
| API Server | Uvicorn |

## 3. Automated Testing

Run the complete test suite:

```powershell
python -m pytest -q
```

For detailed output:

```powershell
python -m pytest tests/ -v
```

### Test Categories

**A. API Testing**
- Verify API health endpoint.
- Verify current metrics endpoint.
- Verify incident analysis endpoint.
- Verify incident history retrieval.

**B. Anomaly Detection Testing**
- Verify statistical detector output.
- Check anomaly scores and deviation fields.
- Validate anomaly result structure.

**C. Root Cause Diagnosis Testing**
- Verify high CPU classification.
- Check probable cause identification.
- Validate incident severity.

**D. Recovery Planning Testing**
- Verify recovery planner operates in DRY_RUN mode.
- Confirm recommendations do not execute system changes.
- Verify operator approval requirements.

**E. Recovery Verification Testing**
- Verify original resource remains high.
- Verify resource improvement.
- Verify newly high resource detection.
- Verify improvement accompanied by a new issue.
- Verify inconclusive results.

**F. Recovery Executor Testing**
- Verify execution is rejected without operator approval.
- Verify behaviour when the target process is not found.
- Verify identification of the dedicated test-service process.
- Verify rejection of unrelated processes.

## 4. Manual Testing

### Dashboard Testing

1. Start the FastAPI backend.
2. Start the Streamlit dashboard.
3. Check API connection status.
4. Observe CPU, memory and disk metrics.
5. Run system analysis.
6. Inspect anomaly detection results.
7. Review application log intelligence.
8. Inspect root cause diagnosis.
9. Review evidence correlation.
10. Inspect trend estimation.
11. Review historical incident information.
12. Inspect recovery recommendations.
13. Open an incident from Recent Incident History.
14. Run recovery verification.

### Controlled Recovery Testing

1. Start the FastAPI backend on port 8001.
2. Start the isolated test service on port 8010.
3. Confirm the test service health endpoint responds successfully.
4. Open the Streamlit dashboard.
5. Navigate to Controlled Recovery Execution.
6. Approve the restart operation.
7. Confirm that the executor identifies the dedicated test-service process.
8. Verify that the service restarts.
9. Confirm the health endpoint returns a healthy response.
10. Check that the API and dashboard remain available.

Expected successful response:

```json
{
  "executed": true,
  "status": "restarted_and_verified",
  "message": "Test service restarted and health verified."
}
```

The recovery executor must remain restricted to the dedicated test service.

## 5. Automated Test Results

The latest verified automated test execution produced the following results:

| Metric | Result |
|---|---:|
| Total tests | 16 |
| Passed | 16 |
| Failed | 0 |
| Warnings | 3 |
| Overall result | Successful |

The three warnings are non-blocking deprecation warnings associated with Starlette/httpx compatibility and the FastAPI startup-event API.

These warnings did not cause test failures.

The controlled recovery operation was also manually tested and returned:

`restarted_and_verified`

This confirms that the isolated test service was restarted and its health was verified.

## 6. Research Evaluation

Further experimental evaluation is required before claiming measured model performance.

### Detection Evaluation
- Precision
- Recall
- F1-score
- False-positive rate
- Detection latency

### Diagnosis Evaluation
- Root cause identification accuracy.
- Top-1 and top-k accuracy against labelled scenarios.

### Recovery Evaluation
- Recovery recommendation correctness.
- Test-service restart success rate.
- Health verification success rate.
- Time required for recovery.
- Regression rate.

### Future Comparative Evaluation
- Threshold-based detection.
- Calibrated statistical detection.
- Advanced machine-learning detection.

Numerical performance results must only be reported after conducting and recording the corresponding experiments.

## 7. Safety Validation

ZENTRIX AI separates recovery planning from controlled recovery execution.

**Recovery planning:**
- Operates in DRY_RUN mode.
- Generates recommendations.
- Does not terminate processes or restart services.

**Controlled recovery execution:**
- Requires explicit operator approval.
- Targets only the dedicated isolated test service.
- Rejects unidentified or unrelated processes.
- Verifies service health after restarting.

The executor does not restart the main ZENTRIX API, arbitrary applications or production services.

Recovery verification based on resource metrics is observational and does not establish that an action caused an improvement.

## 8. Testing Limitations

- Automated tests validate implemented functionality, not production reliability.
- Statistical detection has not yet been evaluated against a large labelled dataset.
- Diagnosis accuracy requires labelled incident scenarios.
- Recovery testing is restricted to the isolated local test service.
- Large-scale load testing and distributed deployment testing remain future work.

---

**ZENTRIX AI | Software Testing and Validation Plan | Research Prototype**