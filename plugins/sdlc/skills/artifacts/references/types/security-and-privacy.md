# Security and privacy design: what the product protects, from what, and how

The security and privacy design records what data and capabilities the product protects, the threats to them, the chosen responses and the risk that remains. A threat model is an analysis inside this document, not a separate type. The document produces security and privacy requirements as SRS IDs. It is not a compliance judgment: a DPIA or similar assessment comes from `run-compliance-assessment` and is recorded as an [assurance assessment](assurance-assessment.md).

| Field | Value |
| --- | --- |
| Set | Standing document; a small system may keep it as a chapter of the [software design description](sdd.md) |
| Standard | None prescribes the sections. It combines NIST SP 800-218 PW.1 (threat modeling as risk modeling; security requirements, risks and design decisions tracked together), the W3C Threat Modeling Guide, STRIDE for security threats and LINDDUN for privacy threats |
| Answers | What are we protecting, from what, and how? |
| Absorbs | Threat model, data classification, trust boundaries, permission model, privacy design, secrets handling, security logging and detection |
| Default home | Application repository `docs/security/`; restricted detail may live in a restricted home, with a pointer from this document |
| Status | `proposed`, then `accepted`; each threat response is `planned`, `implemented`, `verified` or `accepted risk` |
| Written by | `design` with `software-security`; `implement` updates it with a security improvement, and `run-security-review` and `run-security-maintenance` report where it has drifted |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). [`software-security`](../../../software-security/SKILL.md) owns how to perform the analysis; this reference owns what the document must contain.

## Reader questions

A designer, reviewer or operator who was not in the conversation must be able to answer:

1. Which data and capabilities does the product hold, and how sensitive is each?
2. Where are the trust boundaries, and which data crosses them?
3. Who can do what, how are they identified, and how is access granted and revoked?
4. Which threats were analyzed, what response was chosen for each, and what risk remains?
5. Why is each category of personal data processed, on what basis, for how long, and how are data subject rights served?
6. Where do secrets live, and how are they rotated?
7. What is logged, what is not logged, and which events raise an alert?
8. Which security and privacy requirements follow, and which assumptions does the analysis rest on?

## Contract

```markdown
# <Product> security and privacy design

- **Status:** proposed | accepted
- **Owner:**
- **Scope and revision analyzed:**

## Data inventory and classification
Each data category, where it is stored and processed, its classification, and whether it is personal data.

## Trust boundaries and data flows
A data-flow view showing actors, processes, stores, external systems, trust boundaries and the data crossing each.

## Identity and permissions
Authentication, roles or scopes, ownership rules, the permission matrix, administrative access, and grant and revocation.

## Threat analysis
STRIDE per element or flow, and LINDDUN for personal data flows. For each threat: element, threat, response (mitigate, eliminate, transfer or accept), resulting requirement ID, status and remaining risk.

## Assumptions
What the analysis relies on, such as platform guarantees, provider controls or operator behavior, each with an owner.

## Privacy
Per processing purpose: data categories, lawful basis, minimization, retention and deletion, consent where it applies, and how access, correction, deletion and export requests are served.

## Secrets
Each secret, its store, who and what can read it, and its rotation and revocation procedure.

## Logging and detection
Security events logged, data excluded from logs, retention, alerts and who responds.

## Resulting requirements
SRS IDs produced by this analysis, each traced to the threat or privacy purpose it addresses.

## Links
SRS, software design description, API specification, ADRs, assurance assessments and runbooks.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Accepted risk needs a named owner and a revisit trigger. A requirement that this document produces lives in the [SRS](srs.md) with its ID; this document keeps the trace from threat to requirement.

## Write it well

- **Start from assets and flows.** Inventory the data and capabilities first, then draw the flows and boundaries. Threats are found per element and per boundary crossing, so the analysis is only as complete as the flow view.
- **Responses, not lists.** Each threat row ends in a decision: a control that becomes a requirement, a design change, a transfer to a provider, or an accepted risk with an owner. A list of threats without responses is an unfinished analysis.
- **Privacy as its own lens.** Run LINDDUN on flows of personal data. Linkability, identifiability and non-compliance threats do not appear in STRIDE. Record the purpose and lawful basis for each processing purpose, not for the product as a whole.
- **Permissions in one place.** The identity and permissions section is the permission model. The API specification and design description link it rather than restating it.
- **Assumptions are explicit.** A control that depends on a provider, a network rule or an operator step is an assumption with an owner, not a fact.
- **Restricted detail.** Keep exploitable detail, such as unpatched weaknesses or secret locations, in a restricted home and leave a pointer. The main document stays readable by the delivery team.
- **Scale to the system.** A small internal tool may need a page inside the software design description. A product that handles personal data, payments or multi-tenant access needs the full document.
- **Keep it current.** Revisit when a new data category, boundary, provider, role or external interface appears, and after a security incident.

Relationship to other artifacts:

- The [SRS](srs.md) holds the resulting requirements; tests trace to those IDs.
- The [software design description](sdd.md) holds the architecture this analysis examines.
- A DPIA, a security certification or another compliance judgment is an [assurance assessment](assurance-assessment.md) from `run-compliance-assessment`. A privacy threat model supports a DPIA but does not replace it.
- An [ADR](adr.md) records a consequential security trade-off.

Common failures:

- A threat model filed as its own topic document, detached from requirements.
- Threats listed with no response, owner or remaining risk.
- Privacy reduced to "we comply with GDPR" without purposes, bases or retention.
- Secrets or exploitable detail written into a widely readable document.
- An analysis that was accepted once and never revisited after the design changed.

## Readiness checks

- Does every data category have a classification and a stated store?
- Does the data-flow view show every trust boundary and the data crossing it?
- Does every role or scope have stated permissions, and is revocation described?
- Does every threat row have a response, a status and a statement of remaining risk?
- Was LINDDUN applied to the flows that carry personal data?
- Does each processing purpose state its lawful basis, retention and how data subject rights are served?
- Does every accepted risk have an owner and a revisit trigger?
- Is each secret's store and rotation procedure named, with no secret value in the document?
- Are logged security events, excluded data and alerts stated?
- Is every resulting requirement present in the SRS with its ID?
- If a compliance judgment is needed, is it routed to `run-compliance-assessment` rather than asserted here?

## Handoff

`analyze` adds the resulting requirements to the SRS. `implement` builds the controls those requirements describe. `test` covers them in the [test plan](test-plan.md). Operations needs the logging, detection and secrets sections for runbooks. `run-compliance-assessment` uses the privacy section and data inventory as evidence. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

> | ID | Element | Threat (STRIDE / LINDDUN) | Response | Requirement | Status | Remaining risk |
> | --- | --- | --- | --- | --- | --- | --- |
> | T-007 | Booking API to bookings store | Elevation of privilege: a client changes `clientId` in the request to book for another client | Mitigate: derive the client from the access token and ignore the body field; deny with 403 | NFR-sec-004 | Implemented, test pending | Low: depends on token validation (ASM-002, owner: platform team) |
> | P-003 | Booking history export | Linkability: practitioner notes in exports allow linking visits across clinics | Mitigate: exclude notes from client exports; keep exports per clinic | NFR-priv-002 | Planned for M2 | Medium until M2 ships |
