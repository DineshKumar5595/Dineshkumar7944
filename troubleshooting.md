# Troubleshooting Guide: API Timeout Errors

## Document metadata
- Generated: 2026-02-26 06:27 UTC
- System/Service: Order Processing API

## Issue summary
Clients receive intermittent timeout errors when calling the order status endpoint.

## Symptoms
- HTTP 504 responses from API gateway
- Latency spike above 4 seconds
- Retry attempts eventually succeed

## Prerequisites
- Access to API gateway logs
- Access to application metrics dashboard
- Read access to database slow query logs

## Probable root causes
- Database lock contention
- Insufficient API worker threads
- Downstream service latency

## Troubleshooting procedure
1. Confirm incident window and impacted endpoints in gateway logs.
2. Check application CPU, memory, and thread pool saturation.
3. Review database slow query logs for lock waits and high execution time.
4. Correlate spikes with downstream dependency latency metrics.
5. Apply mitigation (scale workers, tune queries, or fail over dependency).

## Verification
1. Run synthetic checks for the affected endpoint for 15 minutes.
2. Confirm p95 latency returns within SLO threshold.
3. Verify timeout error rate remains below 1%.

## Escalation path
- Escalate to Database SRE if lock waits persist after query optimization.
- Escalate to Platform team if worker saturation continues post scaling.
- Escalate to vendor support if downstream SLA breach lasts over 30 minutes.
