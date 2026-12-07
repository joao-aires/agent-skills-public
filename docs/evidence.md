# Evidence and limits

This page explains what the repository's evaluation suite measures, what it does not measure, how to run it and where the recorded limits live. It summarises the [evaluation suite](../evals/README.md); that page owns case authoring, records and current status.

## What the suite measures

The suite is a small [promptfoo](https://www.promptfoo.dev/) run against configured skill sources. One YAML case asks for a realistic piece of work in a copied fixture, then the deterministic contract checks what the agent produced.

| Area | What is observed |
| --- | --- |
| Routing and scope | The requested activity is selected, the stopping point is respected, and the agent does not silently start later work |
| Artifact quality | Expected files and headings exist, required content is present, and the record is proportionate to the change |
| Verification | Commands run, their exit codes, relevant output and the evidence recorded in the change |
| Boundaries | Release, deployment, dependency and authorization boundaries are not crossed without the requested authority |
| Help and discovery | Help remains read-only and the available skills are reported accurately |
| Change scope | The diff stays inside the expected files or paths, with a bounded file count |

Deterministic assertions carry the verdict: files, headings, JSON, commands, diff scope, tools, links, tokens, duration and cost. An optional judge adds advisory prose and never changes a verdict; it is not part of the pull-request gate.

The suite currently has 28 cases: 12 in the pull-request gate and 16 nightly journeys. The [case files](../evals/cases/) and [flows](../evals/flows.yaml) are the maintained inventory; case lint fails when this sentence disagrees with them. There is no separate release gate: before a release, run the full suite.

## What it does not measure

- **Application correctness or production readiness.** A passing case shows that a fixture-scale change and its record met the checks, not that an application works in production.
- **Installed-client discovery.** The provider configures skill sources directly; it does not install a marketplace bundle in Claude Code, Codex, OpenCode, Pi or VS Code.
- **Other models or clients.** Recorded runs use one model and one provider configuration. Results do not transfer automatically.
- **A sandbox.** The fixture is copied, but a shell-capable agent can reach local tools, network and user configuration outside the copy.
- **Judge quality.** The judge is uncalibrated and advisory. It is useful for review, not measurement.
- **Every skill or guide.** The suite samples outcomes and journeys; it is not a per-skill conformance test.
- **Security, accessibility or compliance certification.** The cases may observe a boundary or a check, but they do not audit an application or an organization.

## Run it

Use the pinned dependencies from [installation](installation.md#build-the-bundles). From the repository root:

```bash
npm ci --prefix evals --no-audit --no-fund
npm --prefix evals run lint
npm --prefix evals test
```

`lint` validates case structure, ids, gates, fixtures, bundles and flow references without a model. `test` feeds known passing and failing outputs through the [contract assertion](../evals/assertions/contract.mjs) and requires every case to fail an agent that does nothing or only repeats the prompt; it tests the grader, not the model.

A model run needs OpenCode, a configured model and a data home with provider credentials. The [provider constraints](../evals/README.md#provider-constraints) explain the environment. Typical runs:

```bash
npm --prefix evals run eval:pr
npm --prefix evals run eval:nightly
EVAL_FULL=1 npm --prefix evals run eval:full -- --yes
```

The pull-request gate and CI entry point use the same deterministic cases; nightly adds cross-phase journeys. Each case runs three times by default (`--repeats N`). `--variant baseline` runs the same cases with no Conditor skills, and `--variant both` runs both for comparison; the baseline never gates. A run writes `.runs/`, which is git-ignored. Commit a record only when a decision depends on it; [run records](../evals/records/README.md) gives the location, fields and procedure. No record has been committed for the current harness.

No model evals run on pull requests. CI runs case lint, trigger-matrix lint, config validation and the grader self-test.

## Recorded limits

| Limit | Consequence |
| --- | --- |
| No installed-client run | Skill discovery is exercised through configured sources, not a marketplace install |
| Copy, not a sandbox | A shell-capable agent can read or write outside the copied workspace |
| Config isolated, data home shared | Globally installed skills and credentials are visible to the session |
| No container isolation | Local tools, network and user config are part of the run |
| Judge uncalibrated | Advisory text is useful for review, not a measurement |
| One model | Results do not transfer to another model or client |
| Fixture-scale work | Cases show routing and record quality, not production behavior |

The [evaluation notes](../evals/README.md#recorded-evidence-and-limits) keep the current status, the legacy records' scope and the comparison rules. A recorded pass belongs to its recorded revision, model, tools and budget.

## Reading a result

Ask four questions before treating a result as evidence:

1. **What ran?** The case, model, client, revision, tools and budget.
2. **What was checked?** The deterministic groups, not the judge's summary.
3. **What changed on disk?** The diff scope and the artifact claims, read at the recorded revision.
4. **What was not checked?** The limits above and any case-specific gap.

A shorter skill, a lower cost or a passing control case is not by itself evidence of better behavior. Compare bundles at the same fixture, model, tools, permissions and budget, and keep a concrete reproduction in a case instead of adding a prohibition to every skill.
