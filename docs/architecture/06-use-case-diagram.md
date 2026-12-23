# 06 — Use Case Diagram

## Overview

This use case view describes the main interactions available to the System Operator through the ZENTRIX dashboard.

## Use case diagram

```mermaid
flowchart LR
    OP(["System Operator"])

    subgraph Z["ZENTRIX AI Reliability Platform"]
        UC1(["View System Dashboard"])
        UC2(["Monitor Live Metrics"])
        UC3(["View Application Logs"])
        UC4(["Run Anomaly Analysis"])
        UC5(["View Trends and Forecast"])
        UC6(["Investigate Incidents"])
        UC7(["Run Multi-Agent Analysis"])
        UC8(["View Probable Root Cause"])
        UC9(["Review Recovery Plan"])
        UC10(["Approve Recovery"])
        UC11(["Execute Test-Service Restart"])
        UC12(["Verify Service Health"])
        UC13(["View Recovery Result"])
        UC14(["View Historical Records"])
    end

    OP --- UC1
    OP --- UC2
    OP --- UC3
    OP --- UC4
    OP --- UC5
    OP --- UC6
    OP --- UC7
    OP --- UC8
    OP --- UC9
    OP --- UC10
    OP --- UC13
    OP --- UC14

    UC7 -.->|"Produces"| UC8
    UC9 -.->|"Requires explicit approval"| UC10
    UC10 -.->|"Authorises"| UC11
    UC11 -.->|"Followed by"| UC12
    UC12 -.->|"Produces"| UC13
```

## Main use cases

- View the reliability dashboard.
- Monitor live host resource metrics.
- Review application log information.
- Run anomaly analysis.
- Inspect trends and short-term forecasts.
- Investigate incidents and probable causes.
- Run the five-agent analysis workflow.
- Review recovery recommendations.
- Approve and execute the isolated test-service restart.
- View recovery verification and historical records.

## Primary actor

The System Operator is the primary actor. Recovery approval is an explicit operator action.
