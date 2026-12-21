# Practitioner platform

| Field | Value |
| --- | --- |
| Status | **Accepted** 2026-12-15 by the product owner, with decisions 4, 6 and 7 still open (see Decisions) |
| Date | 2026-12-15 |
| Mode | Build: no earlier accepted PRD covers this product |
| Source | [Practitioner platform direction](practitioner-platform-direction.md), itself a proposal |

This PRD turns the direction document into product intent. It holds no software requirements, design or plan. Those follow in the SRS, SDD and project plan.

## Problem and audience

**Audience.** Independent nutritionists and very small practices with roughly 10–50 active clients. They work asynchronously between appointments and currently use spreadsheets, PDFs and WhatsApp.

**Problem.** Their client work is split across tools, so they cannot quickly tell who needs them today, what changed since they last looked, and what to do next. Admin eats time that should go to follow-through.

**Evidence.** The only source today is the direction document, which describes the current workflow and the pain in the practitioner's terms. No interviews, usage data or support evidence are linked. Treat the problem statement as a well-informed hypothesis until that evidence exists.

**Why now.** A client app already exists elsewhere and holds the tracking data practitioners would oversee. Without a practitioner surface, that data has no professional audience.

**If nothing is done.** Practitioners keep their spreadsheet-and-chat workflow. The client app remains a standalone tracker.

## Desired outcome

A practitioner can open one workspace and, within 5–10 minutes a day, see which clients need attention, understand what changed for each, and act (reply, adjust a plan, add a note). Before and during consultations they can review history and set next actions without switching tools.

Clients stay in control. The connection is explicit and revocable, private notes are never visible to the client, and the client app remains fully useful with no practitioner connected.

## Scope and non-goals

**In scope (the product):** five surfaces (Hoje, Clientes, Client record, Planos, Biblioteca); connection and consent; roster and a single client timeline; dated plans and targets; explainable attention rules and check-ins; one message thread per client; consultations and private notes; AI drafting that never acts. See §6–7 of the direction document for detail.

**First slice (milestone 1, "Connect and see"):** invitation and connection, roster, a read-only client record with timeline and plain trends, and messages. It must be useful alone, as a practitioner's first replacement for the WhatsApp-and-spreadsheet check-in.

**Client-app data is stubbed.** The client app's data is a later integration. Until then the platform reads client tracking data (logs, weight, targets) through a defined boundary backed by a stub. Replacing the stub with the real integration must not change what practitioners see. The product owner will expose the client-app side later (decision 8); until then the stub defines the contract the platform expects.

**Non-goals:**
- EMR/EHR features: diagnoses, prescriptions, labs, medical coding, insurance, billing.
- Team practices, multiple practitioners per client, roles and permission matrices.
- Video calls, real-time chat, native mobile apps (responsive web is enough).
- Marketplace, discovery, client payments, course or content selling.
- Clinic scheduling: rooms, equipment, waitlists, multi-site calendars.
- Training plans in v1 (a later extension reusing the same plan idea).
- Preserving every current practice feature. This is a direction, not a compatibility promise.

## Milestone order

Each milestone must be usable on its own. `plan` turns this order into entry and exit criteria.

1. **Connect and see:** invitation, roster, read-only client record, messages. It comes first because every later feature depends on a consented connection and a client record to act on.
2. **Prescribe:** base plans, assignments, targets, private notes.
3. **Follow through:** attention rules, check-ins, weekly digest. It needs real data flowing, so it sits after the record and plans exist. It is the point where the stub's fidelity matters most.
4. **Consult:** calendar inside Hoje, consultation workspace, wrap-up actions.
5. **Assist:** AI summaries, message drafts, next-action suggestions. It comes last because it needs the data and history the earlier milestones create.
6. **Extend:** training plans, small-team practices, payments. Not committed.

Hoje is the central surface, but its full attention list depends on milestone 3 rules. Milestone 1 ships a simple Hoje (unread messages, new clients) and grows it.

## Success signal

All measures below are **proposed**. None has a baseline, and none is an accepted target. Baseline them before promising numbers.

| Question | Proposed measure |
| --- | --- |
| Is triage fast? | Median time to clear Hoje's attention list |
| Are clients covered? | Share of active clients with a current plan |
| Is follow-through happening? | Share of check-ins reviewed within 48 hours |
| Is consultation prep lighter? | Median time from opening a client record to finalizing a note |
| Are clients doing better? | Days logged per week between consultations (directional, not causal) |
| Is the product retained? | Practitioner retention at three months; active clients per practitioner |

With client data stubbed, none of these can be measured on real use. Milestone 1 can only be judged by a qualitative check with a few practitioners until the integration exists.

## Constraints and dependencies

- **Client app integration.** The platform depends on the client app for accounts, tracking data and the shared food catalog. Account system and catalog are described as shared. How they are shared, and what the client app exposes, is unknown from this repo.
- **Health-adjacent personal data.** Client tracking data, messages and private notes are sensitive. Consent, revocation, private-note isolation and data retention after disconnect need legal and security review (GDPR-type obligations likely, depending on the market). Treat this as R3 work.
- **Language and market.** Surface names are Portuguese (Hoje, Clientes, Planos, Biblioteca), and the launch market is Portugal, in European Portuguese (decision 9).
- **Desktop-first, responsive web.** No native apps.
- **AI.** Draft-only, no automatic sends, no plan assignment, no invented data, with a manual equivalent for every AI surface.
- **Product risks.** The problem is unvalidated with practitioners. A practitioner product is worth little without connected clients, so it depends on client-app adoption. The direction deliberately cuts current features, and an existing user base may object.

## Decisions

Owner for all: the product owner. "Recommended" means the direction document's recommendation, adopted on 2026-12-15.

| # | Decision | Status |
| --- | --- | --- |
| 1 | Scope | **Decided:** nutrition-only for v1; training later as a mirror |
| 2 | Multiple practitioners per client | **Decided:** not in v1 |
| 3 | Detail level | **Decided:** summaries by default, drill-down inside a consented client record |
| 4 | Private notes and plan history after disconnect, and for how long | **Assumed** (2026-12-15), not decided: the direction gave no recommendation, so the proposal in SRS ASM-001 applies. No legal input yet. Retention period still open (SRS DEC-003). Revisit before M2 and before real client data |
| 5 | Calendar | **Decided:** in-app first, sync later |
| 6 | Reminders (email/push vs in-app unread) | **Open.** No recommendation given. Needed by milestone 3. The direction's default of email plus in-app unread applies meanwhile (§7.5) |
| 7 | Pricing | **Open.** Affects packaging, not features. Needed before launch, not before build |
| 8 | Client-app integration | **Decided:** the product owner exposes it later; stubbed now behind a boundary. What the client app must expose is defined by the stub and confirmed when the integration is built |
| 9 | Launch market and language | **Decided:** Portugal, European Portuguese. GDPR and Portuguese data-protection rules apply |
| 10 | Validation users | **Decided:** a handful of friendly nutritionists are available. Interviews and a milestone 1 walkthrough are planned with them. No evidence has been gathered yet |

## Links

- [Practitioner platform direction](practitioner-platform-direction.md) (the source proposal)
- Roadmap, research, strategy and ECR: none yet
