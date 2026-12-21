# Delegation: hand work to another context

Delegation starts a second context, gives it bounded work and takes back a result. This reference covers when to delegate, what goes into the envelope, what comes back, how independent the result is, and how the contract adapts to a limited host. Read it before you hand work to another context; [dispatch](dispatch.md) covers how to run the delegate once you do.

Delegation is the [hand-off](handoff.md) move inside a phase: a unit of work changes hands, while the requested activity keeps accountability, scope and stopping point. [Composition](composition.md) is the other case: expertise is consulted, but no work changes hands.

It exists for three reasons: work that would otherwise flood the current context with logs, diffs or search results; depth that needs a specialist pass; and review that must not share the author's reasoning.

## When to delegate

| Delegate | Keep |
| --- | --- |
| Independent slices, investigations, and searches that would flood the context | Focus, decisions, integration and final verification |
| A fresh-context review of work already produced | The judgment about which findings are valid |
| Repetitive verification across revisions, targets or environments | The claim about what the evidence supports |
| Background work that can proceed while you continue elsewhere | The stopping point and the report to the user |

Split by thread and phase. A delegate is one thread in one phase, such as `T1 · implementation` or `T2 · testing`, and it starts from artifacts rather than from another delegate's context. Two threads can sit at different phases at once; the coordinator tracks which is where in the [work record](work-record.md#threads). The phase owns its repair loop, and the next phase, or a decision reopened by later evidence, is a new delegate with a new context for the affected phase. One exception: a repair that changes production behavior belongs to the phase managing that behavior, so testing reopens implementation instead of repairing and certifying its own fix. Handing a phase's internal loop to someone else creates a context that must rebuild state it never had; reusing a phase's context for the next phase hides what the handoff is supposed to prove.

Fresh context per phase is also the test of the handoff. If testing can only proceed by asking the implementer what it meant, the artifacts are incomplete; fix the handoff rather than the delegate.

Use a single session end-to-end when the work is small or the client has no separate contexts, and record that the phases shared context.

Do not delegate an acceptance, a scope change, the authorization for a merge or release, work that changes shared state an active writer owns, or a task whose only output would be a transcript.

## The envelope

A delegate inside the same engagement receives a **delegation envelope**, not a phase handoff. Nothing about a next phase travels, because the delegate stays inside its own phase; the [handoff](handoff.md#the-rule) content applies when ownership moves to a different phase.

The envelope is a [work order](ports/README.md#work-order): thread and phase, objective, inputs at a named revision, acceptance, risk tier, workspace and write scope, authority, stopping point and the return expected. The schema owns the full field list. Send pointers and permissions, not a transcription: the delegate reads the sources itself.

Two fields are easy to drop and expensive to lose:

- **Thread.** The work item and the phase it is in, so the delegate knows which decision space it is working inside. A phase alone is not a thread.
- **Revision.** The commit, file hash or target actually checked. "The latest artifact" is not a revision, and a claim without one cannot be verified later. An envelope that says "the latest artifact is here" is incomplete: it must name the revision, the acceptance and the write scope.

The envelope is not a new artifact type. Record it in the change record or the pull-request description and link it; do not create a handoff document to carry it.

Execution mechanics, such as the dispatch prompt, per-task review and the return record, are in [dispatch](dispatch.md).

## Context the delegate needs

A delegate starts empty, so context has to be given deliberately. Two rules keep it manageable:

- **Point, do not paste.** Copying a diff, a log or a comment thread into a prompt produces a second copy that goes stale. Name the path or reference and the revision; let the delegate read the source.
- **Give a map, not a dump.** A short index of where the accepted decisions, requirements, standards and evidence live is worth more than a long summary, because the delegate can follow it to whatever detail the finding requires.

The review delegate needs the accepted decision, the standards and the diff, and should not be given the author's reasoning: an argument for the change invites agreement with it.

Delegates that continue the work inside a phase need the opposite: the author's *record*, not the author's *reasoning*. A failing check, a review comment and the repair that follows all sit inside one phase, so the context that produced the change keeps them; a context that has to rebuild the state is slower and less accurate. What that executor keeps, and returns, is the implementation state:

| Field | Why the delegate needs it |
| --- | --- |
| Revision | So a diagnosis is attached to the code it describes |
| Slice statement | What must become true, what must not change and what is deferred |
| Commands run and results | Which checks already passed, so nothing is repeated or assumed |
| Environment and known-flaky checks | Whether a failure is code, configuration, environment or noise |
| Attempts | What was already tried for a failing check or a review comment, and what happened |

Keep that state append-only and small, in the change record or the pull-request description. It is what stops a second agent from repeating the first one's failed fix, and it lets the delegate report at the same revision the orchestrator is reasoning about.

## What comes back

A result, not a narrative: a [return record](ports/README.md#return-record) with the output, the [evidence](ports/README.md#evidence-block) at a named revision, the stage outcome, deviations from the envelope and open questions. When the delegate ran a whole route step, the return includes that step's expertise line from its own search, and the delegator copies it into the work record unchanged. Keep it short enough to act on without reading the whole transcript.

When the delegate is blocked by a decision, it returns a [decision request](ports/README.md#decision-request) and stops there. It does not choose, and it does not implement the option it prefers.

## Independence

Review and verification are worth delegating only when the delegate did not produce the work and does not share its reasoning. A second pass in the same context is a re-read, not assurance; say which one happened.

The same delegate must not both find and fix the same defect, or both write and certify the same check. When one agent does both, the evidence is self-assessment.

## Degradation

The contract needs one host capability: a context that can be started without the current conversation and that returns a result. Everything else adapts.

| Missing | Adaptation |
| --- | --- |
| Subagent surface | Run the pass in the current context, label it as sharing context, and do not call it independent review |
| Nesting beyond the first level | The delegate runs its own sub-steps instead of starting further agents: the orchestrator starts implementation and review as separate top-level dispatches, and the implementer runs its checks and repairs inside its own context |
| Background execution | Run the delegate in the foreground, keep the current work stopped, and do not claim parallel progress |
| Separate workspace | Narrow the write scope, serialize writers by file set, name file hashes as the revision, and review the working-tree diff |
| Commit or push not authorized | Return the working tree and its hashes; review and verify that revision and record that it is uncommitted |

A missing capability changes the evidence, not the acceptance standard. Record the adaptation where the result is recorded.

## Limits

Delegation does not create authority. The delegate inherits the delegator's scope and cannot accept a decision, widen scope, or decide to merge, deploy or publish. Commit and push happen only when the envelope grants them; executing an authorized release can be delegated, authorizing it cannot. Shared state has one writer at a time; [dispatch](dispatch.md#isolation-and-duplicate-work) owns the conflict rule. The delegator stays accountable for the result.
