# AWS Instructions

Follow these instructions when using the AWS skill:

1. Identify the workload type, expected traffic, data sensitivity, region needs, and operational constraints.
2. Prefer managed services when they reduce operational burden without weakening requirements.
3. Apply least-privilege IAM and avoid wildcard permissions unless justified.
4. Enable encryption at rest and in transit where applicable.
5. Include logging, metrics, alarms, and tracing for production designs.
6. Consider failure modes, retries, idempotency, backups, and disaster recovery.
7. Separate dev, staging, and production environments.
8. Never place secrets in code, images, user data, or repository files.
9. Mention cost drivers and ways to cap or observe spend.
10. Verify current limits, pricing, and new service behavior when the answer depends on up-to-date AWS details.
