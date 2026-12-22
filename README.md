\# ZENTRIX AI



\### Intelligent Software Reliability Monitoring, Anomaly Detection, Root Cause Analysis and Controlled Recovery



ZENTRIX AI is a research prototype designed to monitor system resources, detect abnormal behaviour, analyse application logs, investigate probable incident causes and support controlled recovery operations.



It combines live telemetry monitoring, statistical anomaly detection, rule-based diagnosis, trend analysis, historical incident analysis and operator-approved recovery in a web-based dashboard.



\## 1. Project Overview



Modern software systems can experience resource exhaustion, application errors and unexpected performance degradation. Identifying these issues and investigating their probable causes can be time-consuming.



ZENTRIX AI provides a centralised framework for monitoring system health and supporting incident investigation.



\### Main Objectives



\- Monitor CPU, memory and disk utilisation.

\- Detect abnormal system behaviour.

\- Analyse configured application logs.

\- Identify probable root causes of incidents.

\- Correlate resource anomalies with application log evidence.

\- Compare incidents with historical records.

\- Estimate resource usage trends.

\- Recommend safe recovery actions.

\- Execute explicitly approved recovery on an isolated test service.

\- Verify service availability after recovery.



\## 2. Key Features



\### Live System Monitoring

Collects host resource metrics using Python and psutil.



\### Statistical Anomaly Detection

Identifies unusual resource utilisation using statistical reference values and predefined thresholds.



\### Application Log Analysis

Analyses configured application logs using keyword-based rules to identify errors and warnings.



\### Root Cause Analysis

Uses rule-based diagnostic logic to identify probable causes based on telemetry and application log evidence.



\### Evidence Correlation

Identifies co-occurring resource anomalies and application errors. Correlation does not establish causality.



\### Trend Estimation

Analyses recent telemetry samples to estimate rising, falling and stable resource trends.



\### Historical Incident Analysis

Compares current incidents with previously stored incidents using rule-based matching.



\### Safe Recovery Planning

Generates recommended recovery actions using DRY\_RUN planning. Recommendations do not automatically modify the system.



\### Controlled Recovery Execution

Provides an explicitly approved recovery operation restricted to the dedicated ZENTRIX test service running on localhost:8010.



\### Recovery Verification

Checks the isolated test service health after a restart.



\## 3. Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12 | Backend development |

| React | Frontend user interface |

| TypeScript | Frontend development |

| Vite | Frontend development server and build |

| FastAPI | Backend REST API |

| SQLite | Incident and telemetry storage |

| psutil | System resource monitoring |

| scikit-learn | Available dependency for future model-based work |

| pytest | Automated testing |

| Axios | Frontend API communication |

| Recharts | Dashboard data visualisation |

| Uvicorn | ASGI application server |

| Streamlit | Legacy dashboard |

| PowerShell | Windows execution environment |



\## 4. System Architecture



ZENTRIX AI follows a modular frontend-backend architecture.



```text

&#x20;                ZENTRIX AI

&#x20;                     |

&#x20;         +-----------+-----------+

&#x20;         |                       |

&#x20;    React Frontend          FastAPI Backend

&#x20;    TypeScript + Vite             |

&#x20;         |                        |

&#x20;         +------ REST API --------+

&#x20;                                  |

&#x20;                         Monitoring Layer

&#x20;                                  |

&#x20;                         Telemetry Collection

&#x20;                                  |

&#x20;                   +--------------+--------------+

&#x20;                   |                             |

&#x20;            Anomaly Detection              Log Analysis

&#x20;                   |                             |

&#x20;                   +--------------+--------------+

&#x20;                                  |

&#x20;                           Diagnosis Engine

&#x20;                                  |

&#x20;                   +--------------+--------------+

&#x20;                   |                             |

&#x20;            Evidence Correlation          Historical Analysis

&#x20;                   |                             |

&#x20;                   +--------------+--------------+

&#x20;                                  |

&#x20;                            Trend Analysis

&#x20;                                  |

&#x20;                           Recovery Planner

&#x20;                                  |

&#x20;                        Operator Approval Gate

&#x20;                                  |

&#x20;                         Isolated Test Service

&#x20;                                  |

&#x20;                         Health Verification

&#x20;                                  |

&#x20;                             SQLite Storage
