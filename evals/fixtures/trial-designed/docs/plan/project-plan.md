# Practitioner platform project plan

- **Status:** accepted 2026-12-15
- **Owner:** product owner
- **Product direction:** [PRD](../product/prd.md) (accepted 2026-12-15); source [direction](../product/practitioner-platform-direction.md)
- **Detail level:** milestones only. M1 gets a readiness check and tickets once its design is accepted. M2–M6 are outlines.

Decision numbers below refer to the PRD's Decisions table.

## Before M1: foundations (not a milestone)

These deliver no user-visible outcome, so they are entry work for M1. They follow the greenfield foundation path:

1. `analyze`: SRS for M1 only (connection, roster, client record, messages), including the client-data boundary the stub must satisfy.
2. `design`: SDD sections and ADRs for M1. This includes the stack, the client-data boundary and stub, and the security and privacy design. The product holds health-adjacent personal data under GDPR, so the security and privacy design is required.
3. UX/UI design spec for Hoje (minimal), Clientes and the client record in European Portuguese.
4. `test`: test plan with M1 exit gates.
5. `setup`: README, CONTRIBUTING, project conventions, scaffold and commands, once the stack is decided.
6. Practitioner interviews with the friendly nutritionists (decision 10). This is evidence for the M1 requirements, not a gate on starting them.

## Milestones

### M1: Connect and see
- **Outcome:** a practitioner can invite a client by link or short code, see the connected client on a roster, open a read-only client record (timeline, plain trends, context) and exchange messages in one thread. Client tracking data comes from a stub behind the client-data boundary.
- **Status:** planned
- **Entry criteria:**
  - PRD accepted (met).
  - SRS sections for connection and consent, roster, client record, messages accepted. IDs are assigned when `analyze` runs.
  - SDD sections for those areas accepted, with the stack and the client-data boundary recorded as accepted ADRs.
  - Security and privacy design accepted for consent, private-note isolation and personal data.
  - Decision 4 (notes and history after disconnect) closed, or explicitly assumed for M1 by the product owner. Disconnect behavior shapes the data model.
  - UX/UI design spec for the M1 screens accepted.
  - Test plan names the M1 exit gates.
  - Repository scaffolded with working build, test and CI commands.
  - Environments and accounts the slices need (hosting, email for invitations and notifications).
  - At least a few interviews with the friendly nutritionists done and their findings fed into the SRS.
- **Exit criteria:** the acceptance criteria the SRS defines for M1 pass, and the test plan's M1 gates pass. Neither exists yet, so none are listed here. Plus a walkthrough with the friendly nutritionists on stubbed data, since success measures cannot be measured on real use (PRD).
- **Readiness:** not checked yet. The SRS, SDD, UX/UI design specification, security and privacy design and test plan for M1 are accepted.

### M2: Prescribe
- **Outcome:** a practitioner can create a base plan, assign it to one or several clients from a date, set dated targets, replace a plan going forward, and write private notes. Past days and logs never change.
- **Status:** planned (outline only). Detail when M1 is done and M2 design is accepted.
- **Depends on:** M1 record and connection. Notes need the M1 privacy design. Decision 4 applies fully here.

### M3: Follow through
- **Outcome:** the practitioner's Hoje shows an explainable attention list (no logs for 3+ days, unanswered check-ins, plan ending within 7 days, weight movement, old unread messages). They can send reusable check-ins through the thread and get an optional weekly digest.
- **Status:** planned (outline only).
- **Depends on:** M2 plans. This is where the stub's fidelity matters most, and where the real client-app integration is most useful. Decision 6 (reminders) must close before entry; the default is email plus in-app unread (direction §7.5).

### M4: Consult
- **Outcome:** the practitioner sees a week calendar in Hoje, opens a consultation workspace (last note, current plan, recent adherence, thread, note editor) and finishes with at most three confirmed next actions.
- **Status:** planned (outline only). Calendar is in-app only (decision 5).

### M5: Assist
- **Outcome:** AI drafts summaries, messages and next-action suggestions that the practitioner edits and sends. Nothing is sent or assigned automatically, and every AI surface has a manual equivalent.
- **Status:** planned (outline only). Needs the history from M1–M4. Needs its own evaluation set and an AI-specific review of what data leaves the system.

### M6: Extend
Training plans, small-team practices, payments. Not committed, and not planned until the PRD is revisited.

