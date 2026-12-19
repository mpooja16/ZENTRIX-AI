# ZENTRIX AI — Literature Review (2025–2026)

Research directions: AIOps, cloud-native anomaly detection, fault forecasting, root-cause analysis and self-healing operations.

## IEEE publications / IEEE Xplore records

1. **Anomaly Detection and Root Cause Analysis in Cloud-Native Environments Using Large Language Models and Bayesian Networks** (2025), *IEEE Access*, vol. 13, pp. 77550–77564. DOI: [10.1109/ACCESS.2025.3565220](https://doi.org/10.1109/ACCESS.2025.3565220).  
   Relevance: cloud-native anomaly detection and Bayesian-network diagnosis. ZENTRIX design lesson: correlate telemetry with probabilistic causal evidence; evaluate false positives.

2. **Explainable GNN-Based Approach to Fault Forecasting in Cloud Service Debugging** (2025), *IEEE Transactions on Network and Service Management*. DOI: [10.1109/TNSM.2025.3602223](https://doi.org/10.1109/TNSM.2025.3602223).  
   Relevance: explainable graph learning for forecasting faults. Design lesson: model service relationships and expose evidence for predicted faults.

3. **KubeAIOps: An AIOps Framework for Proactive Anomaly and Incident Detection and Root Cause Analysis in Kubernetes** (2026), IEEE conference publication, 2026 6th International Conference on Intelligent Technologies (CONIT). [IEEE Xplore record](https://ieeexplore.ieee.org/document/11621638).  
   Relevance: telemetry, entity-level anomaly detection and RCA. Design lesson: entity-aware baselines and persistent anomalies can help reduce transient alerts.

4. **TAMO-FoA: Tool-Augmented AIOps for Reliable RCA in Cloud-Native Systems** (2026), IEEE conference publication, 2026 IEEE 16th Annual Computing and Communication Workshop and Conference (CCWC). DOI: [10.1109/CCWC67433.2026.11393712](https://doi.org/10.1109/CCWC67433.2026.11393712).  
   Relevance: tool-assisted diagnosis and evidence checking. Design lesson: ground explanations in retrieved telemetry and runbooks.

5. **Self-Healing Enterprise Integration: An AI-Driven Framework for Predictive Failure Detection, Automated Recovery, and Service Resilience** (2026), IEEE conference publication, 10th International Conference on I-SMAC. DOI: [10.1109/I-SMAC70384.2026.11747384](https://doi.org/10.1109/I-SMAC70384.2026.11747384).  
   Relevance: predictive detection and policy-constrained remediation. Design lesson: constrain recovery by service criticality and approval policy.

## Other research publications

6. **MHP-RCA: Multivariate Hawkes Process-based Root Cause Analysis in microservice systems** (2026), *Information and Software Technology*, vol. 189, article 107938. DOI: [10.1016/j.infsof.2025.107938](https://doi.org/10.1016/j.infsof.2025.107938).  
   Relevance: metrics and audit events used to infer causal event relationships and localise process-level causes.

7. **Graph-Augmented Multi-Agent Robust Root Cause Analysis in AIOps** (2026), *Computers, Materials & Continua*, 88(1). DOI: [10.32604/cmc.2026.077908](https://doi.org/10.32604/cmc.2026.077908).  
   Relevance: graph-augmented reasoning across observability signals.

8. **Hypothesize-Then-Verify: Speculative Root Cause Analysis for Microservices with Pathwise Parallelism (SpecRCA)** (2026), arXiv: [2601.02736](https://arxiv.org/abs/2601.02736).  
   Relevance: candidate causes are generated and then verified to improve evidence support.

## Research gap and planned contribution
ZENTRIX aims to integrate a practical closed loop:
1. Collect timestamped host and application telemetry.
2. Detect deviations using a calibrated baseline and evaluate detection quality.
3. Correlate metrics, logs and service health to rank probable causes with evidence.
4. Generate remediation proposals constrained by an allow-list and risk policy.
5. Require operator approval for consequential actions.
6. Verify recovery from post-action signals and retain an audit record.

## Academic integrity
The references above are a starting bibliography. Before final submission, verify each title, author list, venue, year, DOI and full-text methodology on the publisher record or institutional library. Do not call every listed work an IEEE paper: arXiv and other journal papers are separately identified. Do not claim the starter application reproduces a paper's method or results.
