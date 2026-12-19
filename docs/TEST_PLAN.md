# ZENTRIX AI – Test Plan

## 1. Testing Objectives

The purpose of testing is to verify that ZENTRIX AI monitoring, detection, diagnosis, incident storage, recovery planning and recovery verification components operate as expected.

Testing focuses on functional correctness, API responses, data handling and safe recovery behaviour.

## 2. Testing Environment

- Operating System: Windows 10/11
- Programming Language: Python 3.12
- Backend Framework: FastAPI
- Dashboard Framework: Streamlit
- Database: SQLite
- Testing Framework: pytest

## 3. Automated Testing

Run the complete test suite:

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
- Check anomaly score and deviation fields.
- Validate anomaly result structure.

**C. Root Cause Diagnosis Testing**
- Verify high CPU classification.
- Check probable cause identification and severity.

**D. Recovery Planning Testing**
- Verify recovery planner operates in DRY_RUN mode.
- Confirm no recovery action is executed.
- Verify operator approval requirement.

**E. Recovery Verification Testing**
- Verify original resource remains high.
- Verify resource improvement.
- Verify newly high resource detection.
- Verify improvement accompanied by a new issue.
- Verify inconclusive results.
- Verify identification of newly high resources.

## 4. Manual Testing

1. Start the FastAPI backend.
2. Start the Streamlit dashboard.
3. Check API connection status.
4. Observe current CPU, memory and disk metrics.
5. Run system analysis.
6. Inspect anomaly detection results.
7. Review application log intelligence.
8. Inspect root cause diagnosis.
9. Review evidence correlation.
10. Inspect trend estimation.
11. Review historical incident comparison.
12. Inspect the dry-run recovery recommendation.
13. Open an incident from Recent Incident History.
14. Run recovery verification.
15. Check the displayed verification status.

## 5. Current Automated Test Results

The current automated test suite has completed successfully:

- Total tests: 12
- Passed: 12
- Failed: 0
- Execution status: Successful

Three deprecation warnings were reported by the installed testing dependencies and FastAPI startup-event API. These did not cause test failures.

## 6. Research Evaluation

Further experimental evaluation is required before claiming measured model performance.

### Detection Evaluation
- Precision
- Recall
- F1-score
- False-positive rate
- Detection latency

### Diagnosis Evaluation
- Root cause identification accuracy
- Top-1 and top-k accuracy against labelled scenarios

### Recovery Evaluation
- Recovery recommendation correctness
- Observed improvement rate
- Time to observed improvement
- Regression rate

### Future Comparative Evaluation
- Threshold-based detection
- Calibrated statistical detection
- Advanced machine-learning detection

Numerical performance results must only be reported after conducting and recording the corresponding experiments.

## 7. Safety Validation

The recovery planner must remain in DRY_RUN mode.

Tests must confirm that:
- No process is terminated.
- No service is restarted.
- No system configuration is modified.
- Recovery recommendations require operator approval.

Recovery verification is observational and does not establish that a recovery action was performed.

---

**ZENTRIX AI | Software Testing and Validation Plan**