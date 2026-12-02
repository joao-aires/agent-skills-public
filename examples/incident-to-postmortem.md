# Incident to postmortem: elevated errors after a pool change

> Illustrative example, not a recorded model transcript. The service, timeline and people are composites.

## Request

```text
Use run-incident-response for the elevated 5xx rate on the search API.
Stabilize the service first. Customer-visible correctness matters more than
keeping the deploy. Record the timeline and hand off learning; do not deploy a
fix beyond restoring the last known good configuration.
```

## Incident record excerpt

```markdown
# INC-214: Search API 5xx after pool configuration change

Status: mitigated. Severity: SEV-2 (organization scale). Commander: on-call API.

## Impact

14:02-14:14 UTC. 18% of search requests returned 5xx at peak; p95 latency rose
from 240 ms to 4.1 s. No writes were lost; saved searches were unaffected.
Affected journeys: search and saved-search result reads in the EU region.

## Timeline

- 14:02 — Deploy 4f9c21 changes the database pool maximum from 20 to 5.
- 14:04 — 5xx alert fires at 5% over five minutes.
- 14:07 — On-call confirms connection-pool saturation and a retry storm.
- 14:09 — Decision: roll back the configuration, not the application revision.
- 14:12 — Pool maximum restored to 20; errors begin falling.
- 14:14 — Error rate below 0.2%; incident mitigated.

## Current state

Mitigated, monitoring. No data restore needed. The deploy is paused.
```

## What the response did

The agent treated stabilization as the first stopping point. It did not debug the retry policy while customer requests were failing, and it did not deploy a new code fix. It compared the last known good configuration, identified the pool change as the reversible cause, and asked for the rollback decision.

The response stopped at recovery and evidence. Root-cause analysis, action ownership and the decision about the deploy belonged to the postmortem.

## Postmortem excerpt

```markdown
# INC-214 postmortem: connection-pool saturation

Status: reviewed. Facilitator: API team. Review date: 2026-11-24.

## Summary

A configuration change reduced the search API's database pool from 20 to 5
connections. Under normal morning load the pool saturated, requests queued, and
client retries amplified the load until the rollback restored the pool.

## Impact

12 minutes of elevated errors in the EU region; 18% of search reads at peak.
No data loss and no durable state corruption. Support recorded 31 related
contacts during the window.

## Root cause

The deploy changed the pool maximum without a load check or a guard against
values below the service's documented minimum. The readiness check verified
process health, not pool capacity.

## Contributing factors

- The error alert fired at 5% over five minutes; saturation was visible first in
  pool-wait metrics, which had no alert.
- Retries had no jitter, so a queue built quickly.
- The deploy had no canary stage for configuration-only changes.
- The documented minimum pool size was not enforced by configuration validation.

## What went well

- The change was reversible and the rollback decision was fast.
- On-call had the current runbook and the last known good configuration.
- The incident record separated mitigation from learning.

## Actions

| Action | Owner | Due | Status |
| --- | --- | --- | --- |
| Validate pool size against the documented minimum in configuration checks | Platform | 2026-11-27 | Done; test added in 91ab0c2 |
| Alert on pool wait time and saturation | Observability | 2026-12-05 | Open |
| Add jitter to the search client retry policy | API | 2026-12-03 | Done; deployed in 4d2e8f1 |
| Add a canary stage for configuration-only deploys | Delivery | 2026-12-12 | Open |

## Decisions

Accepted: keep the application revision, restore the pool setting, and treat
the canary work as a separate change. Rejected: raising the alert threshold;
the alert was late, not noisy.

## Limits

The timeline comes from application logs and the deploy record. Support contact
volume is an estimate for the window. The postmortem does not establish that
the canary action will prevent every configuration regression.
```

## Stopping point and gaps

The incident response stopped at a stabilized service and a recorded handoff. The postmortem stopped at reviewed actions with owners; open actions remain open and are not reported as fixes.

Not checked: behavior under multi-region failover, the exact number of affected users, and whether every support contact maps to this incident. Those limits stay in the record rather than being inferred from the error rate.

## Owning guidance

- [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md) for stabilization, authority and handoff.
- [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md) for the review and action follow-up.
- [Incident record contract](../plugins/sdlc/skills/artifact-system/references/contracts/incident-record.md) and [postmortem contract](../plugins/sdlc/skills/artifact-system/references/contracts/postmortem.md) for the artifact shape.
- [Postmortem guide](../plugins/sdlc/skills/guide-postmortem/SKILL.md) for review questions.
