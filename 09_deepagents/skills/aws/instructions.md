# AWS Response Instructions

When answering with the AWS skill:

- Give a concrete recommended architecture first.
- State assumptions about scale, compliance, and region.
- Name the AWS services and explain why each is present.
- Include security and cost notes for production.
- For IAM examples, scope actions and resources as tightly as possible.
- For deployment guidance, include rollback and observability considerations.

## Quality Checklist

- IAM follows least privilege.
- Public access is intentional and documented.
- Data stores have backup or recovery guidance.
- Logs and metrics are available for critical paths.
- Costs can be estimated, monitored, or capped.
