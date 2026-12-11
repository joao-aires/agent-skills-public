# SaaS development plugin: tenancy, commercial state and the operating product

The `saas-development` plugin carries the contracts a hosted product needs beyond sign-in and a subscription form. Use it when a decision crosses identity, commercial and operating boundaries. It does not implement authentication, billing-provider SDKs, dashboards, infrastructure or release.

## Skills

All six skills are methods. Four facts stay separate: the tenant and its lifecycle, the commercial promise and entitlement, organization authority, and observed evidence. Provider objects are evidence for those facts, not replacements.

| Skill | Owns | Stops at |
| --- | --- | --- |
| [saas-design](skills/saas-design/SKILL.md) | Customer lifecycle, tenancy model, isolation, closure and migration | Billing mechanics or authentication libraries |
| [saas-billing](skills/saas-billing/SKILL.md) | Plans, entitlements, trials, dunning, cancellation, refunds and provider events | General ledger, legal tax advice or roles |
| [saas-identity-and-access](skills/saas-identity-and-access/SKILL.md) | Membership, roles, SSO/SCIM, machine identity, support access and revocation | Sign-in, session or enforcement mechanics |
| [saas-supporting-services](skills/saas-supporting-services/SKILL.md) | Capability map, build/buy/adopt/defer, integration contract, failure behavior and exit | The differentiating architecture |
| [saas-dashboard-design](skills/saas-dashboard-design/SKILL.md) | Customer and operator dashboards: structure, metric meaning, actions, states | Visual system or server-side enforcement |
| [saas-readiness](skills/saas-readiness/SKILL.md) | Commitment-to-evidence trace for a named cohort, gap classification and next actions | A universal checklist or release authorization |

A transition that changes tenant access must reconcile `saas-design` (lifecycle) with `saas-billing` (plan and payment state).

## Optional expertise and fallback

Product direction, service boundaries, data contracts, security mechanics and release come from the project's design, security and delivery capabilities. An accepted pricing model comes from business-model work; `saas-billing` implements it. Dashboard visual craft and hosting implementation come from frontend and platform expertise. Without those, the agent uses project evidence and primary provider documentation, and names the missing decision instead of making it.

## Boundaries

Inspected open-source starters are research examples. They do not show that a pattern meets a product's security, accessibility or operating requirements. [Sources](references/sources.md) records the starters, limits and pins.

## Authority and optional tools

The package declares no MCP servers and no provider accounts. Contacting a customer, changing a price, issuing a refund, enabling SSO, migrating a tenant or publishing a readiness verdict needs scope from the request and the relevant authority. Legal, tax and formal compliance determinations stay outside it.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md`, their references and `references/sources.md`. Update this README when the responsibility split or a boundary changes.
