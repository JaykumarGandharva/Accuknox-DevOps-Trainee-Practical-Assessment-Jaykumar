# Automation and Monitoring Scripts

## Overview

This project contains automation scripts developed to address operational monitoring tasks.

The implementation focuses on monitoring system health and validating application availability using Python-based utilities.

The scripts are designed to be lightweight, easy to execute, and useful for basic infrastructure and service monitoring scenarios.

---

## Project Structure

```text
PS2-Automation/
├── app_health_checker.py
├── health_monitor.py
├── app_health.log
├── health_monitor.log
└── README.md
```

---

## Objective

This project implements two automation tasks:

1. System Health Monitoring Script  
2. Application Health Checker  

The goal is to automate health validation and provide visibility into both system and application status.

---

# Script 1 — System Health Monitoring

File:

```text
health_monitor.py
```

## Purpose

This script monitors the health of a Linux system by checking key resource and process metrics.

The monitoring process helps identify situations where system usage crosses defined thresholds.

---

## Monitored Metrics

The script evaluates:

- CPU usage
- Memory utilization
- Disk usage
- Running processes

Threshold validation allows the script to detect abnormal or high resource consumption.

Example conditions:

```text
CPU Usage > Threshold
Memory Usage > Threshold
Disk Usage > Threshold
```

---

## Features

- System resource monitoring
- Threshold-based alerting
- Log generation
- Console output support
- Lightweight execution

---

## Logging

Output is written to:

```text
health_monitor.log
```

The log records:

- Resource utilization details
- Alert conditions
- Monitoring results

---

## Workflow

Monitoring flow:

```text
Collect System Metrics
        ↓
Compare With Thresholds
        ↓
Generate Alerts
        ↓
Write Logs / Display Results
```

---

# Script 2 — Application Health Checker

File:

```text
app_health_checker.py
```

## Purpose

This script checks whether an application or web endpoint is functioning correctly.

The validation process is based on HTTP response status codes.

The script determines whether the target application is:

- **Up** — reachable and responding correctly
- **Down** — unavailable or returning unexpected responses

---

## Features

- HTTP availability checks
- Response code validation
- Service status reporting
- Log generation
- Simple execution workflow

---

## Health Validation Logic

The script evaluates HTTP responses returned by the target application.

Typical validation:

```text
2xx / Expected Response → Application Up
Unexpected Response → Application Down
Connection Failure → Application Down
```

---

## Logging

Output is written to:

```text
app_health.log
```

The log may include:

- Timestamp
- Target endpoint
- HTTP response code
- Health status

---

## Workflow

Application check flow:

```text
Send HTTP Request
        ↓
Receive Response
        ↓
Validate Status Code
        ↓
Report Health Status
        ↓
Write Log Output
```

---

## Technology Used

This implementation uses:

- Python
- Standard system monitoring libraries
- HTTP request handling
- File-based logging

---

## Result

These scripts provide a simple and practical approach to automation and monitoring.

The implementation demonstrates:

- Infrastructure health monitoring
- Application uptime validation
- Logging and alert generation
- Basic operational automation using Python