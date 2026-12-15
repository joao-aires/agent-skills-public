# Practitioner platform — product direction

Status: **proposal**, December 2026. Direction only: this document defines what the practitioner product should be and do, not how it is built. It deliberately avoids APIs, schema, permissions mechanics and migration steps. Companion to the simplified client PRD; where this conflicts with current practitioner workflows, this is the proposed direction and the workflow doc remains the description of current behavior.

## 1. What this is

A workspace for independent nutritionists to keep a small roster of clients on track between consultations. The unit of work is a **client relationship**, not a consultation, a note, or a plan.

The platform exists to answer three questions fast:

1. Who needs me today?
2. What changed since I last looked?
3. What is the next useful action?

It is not an EMR, not a clinic management suite, not a course platform, and not a second copy of the client app with more tabs.

## 2. Relationship to the client app

Two surfaces, one account system, one shared catalog:

- **Client app:** phone-first personal tracker. Works completely alone.
- **Practice:** desktop-first professional workspace. Adds oversight, plans and communication on top of a client's own tracking.

The connection is explicit and revocable. A practitioner never sees a person who has not connected, and a client's own records stay theirs. The practitioner contributes plans, targets, messages and private notes.

Practice is **nutrition-first**. Training plans are a later extension that reuses the same plan/assignment idea, not a second product.

## 3. Target practitioner

An independent nutritionist or a very small practice, roughly 10–50 active clients, working asynchronously between appointments, currently juggling spreadsheets, PDFs and WhatsApp. They want less admin and better follow-through, not a hospital system.

They are not a clinic with rooms, billing codes, insurers or multi-disciplinary teams.

## 4. Core loop

**Daily (5–10 minutes):** open Today → work the short attention list → open a client → reply, adjust or note → done.

**Between consultations:** the client logs in their app; the practitioner watches adherence, reads check-ins and sends a message when it matters.

**Consultation:** open the appointment → review history → write a private note → set one or two next actions.

Everything in the platform should make one of these three moments shorter.

## 5. Principles

1. **Attention over information.** Show the few clients who need action, not a dashboard of everything.
2. **One client record, one timeline.** Stop splitting a person across five tabs.
3. **A plan is a dated instruction, not a document to administer.** Assign it, replace it, move on.
4. **Asynchronous by default.** No presence, typing or “instant reply” expectations.
5. **Private means private.** Clinical notes never appear in anything the client can see.
6. **AI drafts, never acts.** Summaries and suggestions are inputs to a human decision.
7. **Small practice is simple.** One practitioner per client in v1; no role or permission matrix.

## 6. Surface map

Five surfaces, not nine.

| Surface | Job | Contains |
| --- | --- | --- |
| **Hoje** | Triage | Today's appointments, unread messages, check-ins to review, clients off track, unfinished notes. A quiet week view of the calendar lives here. |
| **Clientes** | Manage the roster | Search and filters (needs attention, new, inactive), last log, plan status, next consultation, adherence at a glance. |
| **Client record** | Understand and act | Three views: **Visão geral** (timeline + trends), **Plano** (current and past assignments), **Notas** (private). The message thread is one action away and summarized in the timeline. |
| **Planos** | Prepare and assign | Reusable base plans, meal templates, target presets, assignment history. |
| **Biblioteca** | Reuse | Foods, recipes, plan templates, check-in templates, note snippets. |

Settings live in the profile menu. Resources (PDFs, links) attach to a client or a plan; they are not a separate library destination.

**Removed as top-level surfaces:** a separate Caixa de entrada (folded into Today), a separate Agenda destination (folded into Today and the client record), the five client tabs (collapsed to three views), and a second practice “worklist” that duplicates Today.

## 7. Feature direction

### 7.1 Connection and consent

- Invite by link or short code; the client confirms in their app.
- One active practitioner per client for nutrition in v1.
- Consent is one clear package: the practitioner may see tracking summaries, plans and messages. Private notes are always excluded.
- Ending the connection is a single action; live access stops immediately. What happens to notes and plan history afterwards is an open policy question (see §10).
- No per-plan acceptance, no consent editor, no capability matrix in the normal flow.

### 7.2 Roster and client record

- The roster is a working list, not a directory: it shows who is off track, who is new, who has no current plan and who has an upcoming consultation.
- The client record opens on a **timeline**: logs summarized by day, messages, check-ins, notes and consultations interleaved in date order, with filters.
- A compact header answers: current plan and end date, next consultation, adherence for the last 7 and 28 days, and the three or four actions that matter (message, assign plan, add note, book consultation).
- **Trends** are intentionally plain: weight, intake versus target, and logging consistency over 4 and 12 weeks. No clinical scores, risk badges or micronutrient dashboards.
- **Context** is a short, practitioner-written block: goals, allergies/restrictions, preferences, relevant history. It is not a diagnosis database and does not attempt medical coding.

### 7.3 Plans and targets

- A **base plan** is a reusable meal plan (days × meal slots × foods/recipes) plus optional targets.
- Assign it to one or several clients from a start date. Each client receives an independent copy.
- Replacing a plan applies from a chosen date forward; past days and logs never change.
- Target changes are dated instructions with a short note (“higher protein for 4 weeks”), not a new document to manage.
- History is a simple list: what was assigned, to whom, from when, by whom, and when it was replaced.
- No revision browser, publication preview, pinning workflow or per-plan acceptance step.

### 7.4 Attention and monitoring

- **Adherence** is days logged versus days planned, plus whether planned meals were actually confirmed.
- **Attention rules must be explainable to the practitioner**, for example: no logs for 3+ days; check-in unanswered for 3+ days; weight moved more than an agreed band in two weeks; a plan ends within 7 days; an unread message is older than 24 hours.
- These are prompts to look, never diagnoses or risk scores.
- An optional weekly digest per client summarizes adherence, weight direction and open items.
- Practice-level overview is deliberately minimal: active clients, clients off track, unread, upcoming consultations.

### 7.5 Communication

- One thread per client. Messages, check-in requests and shared resources all live in that thread.
- A **check-in** is a short reusable form, three to five questions (adherence, hunger, energy, free note). Responses appear in the thread and on the timeline.
- Notifications default to email plus in-app unread state. No real-time chat expectation.
- No separate inbox surface, no read-receipt theatre, no “typing…” indicators.

### 7.6 Consultations and notes

- An appointment has a date, duration, location or method, and a status.
- Starting a consultation opens a workspace with the last note, current plan, recent adherence and weight, and the message thread alongside the note editor.
- A note is private and free-text by default, with optional template/snippet support. Draft, then finalize. Autosave starts only after an explicit first save.
- A **wrap-up** step offers at most three next actions: a follow-up task, a check-in, or a plan change. The practitioner confirms each one.
- No ADIME tabs, no diagnosis codes, no medical-record standards in v1.

### 7.7 Library

- Foods and recipes are shared with the client app, so both sides see the same catalog.
- Base plans, check-in templates and note snippets are practitioner-owned and reusable.
- Resources are links or files attached to a client thread or a plan; they are not a content-management surface.

### 7.8 AI direction

- **Summarize since last consultation:** draft a review from logs, messages and notes, for the practitioner to edit.
- **Draft a message or check-in:** tone and content suggestions, sent only by the practitioner.
- **Suggest next actions:** for example, “adherence dropped on weekends; consider a check-in.”
- Constraints: draft-only, no automatic sends, no plan assignment, no diagnosis, no invented data. Every AI surface has a manual equivalent.

## 8. Non-goals

- EMR/EHR features: diagnoses, prescriptions, lab results, medical coding, insurance or billing.
- Team practices, multi-practitioner roles, supervision or handover workflows.
- Video calls, real-time chat, native mobile apps (responsive web is enough).
- Marketplace, discovery, client payments, course or content selling.
- Hospital/clinic scheduling: rooms, equipment, waitlists, multi-site calendars.
- Migrating or preserving every current practice feature. This is a direction, not a compatibility promise.

## 9. Rough sequencing

Direction, not a schedule.

1. **Connect and see:** invitation, roster, client record (read-only), messages.
2. **Prescribe:** base plans, assignments, targets, private notes.
3. **Follow through:** attention rules, check-ins, weekly digest.
4. **Consult:** calendar inside Today, consultation workspace, wrap-up actions.
5. **Assist:** AI summaries, message drafts, next-action suggestions.
6. **Extend:** training plans, small-team practices, payments.

Each phase should be usable on its own. The client app must remain fully useful without any practitioner connected.

## 10. Open questions

1. **Scope:** nutrition only, or nutrition plus training from day one? Recommended: nutrition-only for v1, training as a mirror later.
2. **Multiple practitioners:** can one client have a nutritionist and a trainer? Recommended: not in v1.
3. **Detail level:** does the practitioner see individual foods and portions, or only summaries? Recommended: summaries by default, with drill-down inside a consented client record.
4. **Calendar:** in-app only, or two-way sync with Google/Outlook? Recommended: in-app first, sync later.
5. **After disconnect:** does the practitioner keep private notes and assignment history, and for how long? Needs a clear, stated policy, not an implicit one.
6. **Pricing:** free client app plus paid practice, or per-active-client pricing? Affects packaging, not features.
7. **Reminders:** do check-ins need email/push reminders, or is the in-app unread state enough for v1?

## 11. Success measures

Keep these few, and baseline them before promising targets.

| Question | Measure |
| --- | --- |
| Is triage fast? | Median time to clear Today's attention list. |
| Are clients covered? | Share of active clients with a current plan. |
| Is follow-through happening? | Share of check-ins reviewed within 48 hours. |
| Is consultation prep lighter? | Median time from opening a client record to finalizing a note. |
| Are clients doing better? | Days logged per week between consultations (directional, not causal). |
| Is the practice product retained? | Practitioner retention after three months and active clients per practitioner. |

## 12. Keep / cut against the current product

| Current capability | Direction |
| --- | --- |
| Hoje + Próximos passos + Caixa de entrada | One Today attention list. |
| Separate Agenda destination | Week view inside Today; next consultation on the client header. |
| Five client tabs (Resumo, Evolução, Perfil, Planos, Acompanhamento) | Three views (Visão geral, Plano, Notas), thread one action away. |
| Biblioteca with plans, resources and note models | Plans + Library; resources attach to threads/plans. |
| Care authority and consent packages | One simple connection consent, revocable at any time. |
| Publication preview and revision pinning | Assign/replace from a date, with plain history. |
| Revision browser and per-plan acceptance | No; the client sees the assigned plan, the practitioner owns changes. |
| ADIME and structured note tabs | Free note with snippets/templates. |
| Questionnaire requests | Check-ins in the client thread. |
| Clinical “Evolução” framing | Plain trends: weight, intake vs target, logging consistency. |
| Messaging as a sub-tab | The client thread, summarized in the timeline. |
| Demo identity / role selection | Real accounts; one practitioner per client. |
