# ZENTRIX AI - Literature Review (2025-2026)

## Research Scope

This literature review covers research in AIOps, cloud-native anomaly detection, fault forecasting, root cause analysis (RCA), multi-agent diagnosis and automated recovery. These research areas provide the background for the design and development of ZENTRIX AI.

## 1. IEEE Publications

### 1. Anomaly Detection and Root Cause Analysis in Cloud-Native Environments Using Large Language Models and Bayesian Networks (2025)

- **Journal:** IEEE Access, Volume 13, pp. 77550-77564.
- **DOI:** https://doi.org/10.1109/ACCESS.2025.3565220
- **Relevance:** Combines anomaly detection using large language models with Bayesian networks for probabilistic incident diagnosis.
- **Design insight:** Telemetry evidence and relationships between system components are important for identifying probable failure causes.

### 2. Explainable GNN-Based Approach to Fault Forecasting in Cloud Service Debugging (2025)

- **Journal:** IEEE Transactions on Network and Service Management, Volume 22, Issue 6, pp. 5640-5657.
- **DOI:** https://doi.org/10.1109/TNSM.2025.3602223
- **Relevance:** Uses Graph Neural Networks to forecast faults and explain failure propagation across cloud services.
- **Design insight:** Explainable fault analysis can help operators understand which components may contribute to service degradation.

### 3. KubeAIOps: An AIOps Framework for Proactive Anomaly and Incident Detection and Root Cause Analysis in Kubernetes (2026)

- **Conference:** 2026 6th International Conference on Intelligent Technologies (CONIT).
- **IEEE Xplore:** https://ieeexplore.ieee.org/document/11621638
- **Relevance:** Presents an entity-centric AIOps framework for telemetry collection, anomaly detection and root cause analysis in Kubernetes environments.
- **Design insight:** Entity-specific monitoring and persistence checks can help reduce unnecessary alerts caused by temporary metric spikes.

### 4. TAMO-FoA: Tool-Augmented AIOps for Reliable RCA in Cloud-Native Systems (2026)

- **Conference:** 2026 IEEE 16th Annual Computing and Communication Workshop and Conference (CCWC).
- **DOI:** https://doi.org/10.1109/CCWC67433.2026.11393712
- **Relevance:** Combines tool-augmented perception, operational procedures and multimodal reasoning for more reliable root cause analysis.
- **Design insight:** Diagnostic explanations should be grounded in retrieved telemetry, logs and operational evidence.

### 5. Self-Healing Enterprise Integration: An AI-Driven Framework for Predictive Failure Detection, Automated Recovery, and Service Resilience (2026)

- **Conference:** 2026 10th International Conference on I-SMAC.
- **DOI:** https://doi.org/10.1109/I-SMAC70384.2026.11747384
- **Relevance:** Studies predictive failure detection and policy-constrained automated recovery in enterprise integration environments.
- **Design insight:** Recovery actions should consider service criticality, failure severity and operational policies.

## 2. Other Research Publications

### 6. MHP-RCA: Multivariate Hawkes Process-based Root Cause Analysis in Microservice Systems (2026)

- **Journal:** Information and Software Technology, Volume 189, Article 107938.
- **DOI:** https://doi.org/10.1016/j.infsof.2025.107938
- **Relevance:** Uses multivariate event relationships and process-level information to improve root cause localization in microservice systems.
- **Design insight:** Combining telemetry with application and process-level events can provide more detailed diagnostic evidence.

### 7. Graph-Augmented Multi-Agent Robust Root Cause Analysis in AIOps (2026)

- **Journal:** Computers, Materials & Continua, Volume 88, Issue 1.
- **DOI:** https://doi.org/10.32604/cmc.2026.077908
- **Relevance:** Combines graph-based observability data with specialized agents for collaborative root cause analysis and verification.
- **Design insight:** Separating navigation, diagnosis and verification responsibilities can improve the structure and reliability of incident analysis.

### 8. Hypothesize-Then-Verify: Speculative Root Cause Analysis for Microservices with Pathwise Parallelism (2026)

- **Conference:** IEEE/ACM 48th International Conference on Software Engineering, New Ideas and Emerging Results (ICSE-NIER 2026).
- **Authors:** Lingzhe Zhang, Tong Jia, Yunpeng Zhai, Leyi Pan, Chiming Duan, Minghua He, Pei Xiao and Ying Li.
- **DOI:** https://doi.org/10.1145/3786582.3786803
- **Preprint:** https://arxiv.org/abs/2601.02736
- **Relevance:** Proposes a hypothesize-then-verify approach in which multiple candidate root causes are generated and independently verified.
- **Design insight:** A diagnosis should be treated as a hypothesis that needs supporting evidence rather than as an automatically confirmed conclusion.

## 3. Research Gap

The reviewed studies demonstrate progress in anomaly detection, fault forecasting, multimodal root cause analysis, collaborative reasoning and automated recovery.

However, there is a practical need for an integrated and explainable software reliability prototype that brings together:

1. Host-level and application-level telemetry collection.
2. Statistical anomaly detection and trend-based risk estimation.
3. Evidence-based ranking of probable incident causes.
4. Historical incident storage and comparison.
5. Recovery recommendations with operator approval.
6. Restricted recovery execution and post-action health checks.

ZENTRIX AI addresses this practical integration need through a modular monitoring, analysis and controlled-recovery prototype.

## 4. Proposed Contribution of ZENTRIX AI

The current implementation provides:

- Real-time host telemetry collection.
- Statistical anomaly detection and trend analysis.
- Heuristic root cause ranking using available system evidence.
- Application log analysis and evidence correlation.
- Historical incident storage using SQLite.
- Recovery planning with a dry-run approach.
- Approval-gated restart of a dedicated isolated test service.
- Health verification of the isolated test service after restart.
- Automated testing of core API, diagnosis and recovery components.

The current recovery executor is deliberately restricted to the dedicated test service running on localhost. It does not restart arbitrary applications or system services.

## 5. Current Limitations and Future Research

The current prototype uses statistical and heuristic methods rather than a fully trained predictive machine-learning model. Its diagnosis scores are not calibrated probabilities, and evidence correlation does not establish proven causality.

Future research can explore:

- Machine-learning-based anomaly detection using calibrated datasets.
- Graph-based service dependency modelling.
- More advanced causal root cause analysis.
- Multi-agent diagnostic orchestration.
- Policy-based recovery for additional isolated services.
- Quantitative evaluation using precision, recall, F1-score and recovery time.

## 6. Academic Integrity

The publications listed above provide research background and design insights. ZENTRIX AI does not claim to reproduce their algorithms, datasets, experimental results or performance metrics.

Publication titles, authors, venues, years and DOI information should be checked against the publisher records before final academic submission. Research findings from other publications must not be presented as experimental results of ZENTRIX AI.

