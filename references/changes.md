# Architecture and controlled changes

## Design

Ask which traffic is in scope, what must remain private, acceptable downtime and the success metric. Map DNS authority, TLS boundaries, identity enforcement, caching and origin reachability. Label existing services and constraints. For each proposal show one normal request and one failure path. Compare operational ownership, reliability and features available on the target plan. Verify entitlements before promising features.

Example for a synthetic storefront at shop.example.com with two origins

- Cache versioned public assets. Keep authenticated orders isolated. Verify distinct anonymous and signed-in responses with synthetic users.
- Define a readiness check that reflects order processing. Check capacity with one origin unavailable using a simulation or approved staging test.
- Measure checkout success, origin errors and latency against a baseline. Roll back the last scoped change if a control fails.

## API and infrastructure as code

1. Identify the authoritative configuration owner. If Terraform manages the resource, inspect the pinned provider version, module and workspace. Avoid concurrent dashboard changes that introduce drift.
2. Consult the [API reference](https://developers.cloudflare.com/api/) or [Terraform guide](https://developers.cloudflare.com/terraform/) for the current schema. Check account versus zone scope, pagination and required token permissions. Use a configured secret provider. Keep tokens out of commands, reports and repositories.
3. Read the current object. Preserve rule ordering and unaffected fields. Check [single-rule update semantics](https://developers.cloudflare.com/ruleset-engine/rulesets-api/update-rule/) before using any collection replacement. Treat plan files, state and exports as sensitive.
4. Present the minimal diff, expected impact and rollback. Validate syntax and inspect the plan for replacements or deletes. If execution is authorized, recheck scope and current revision before applying. On an ambiguous timeout read back before retrying.
5. Verify the resulting object and test both a target and an unaffected control. Record the observed outcome. Roll back only within the authorized scope and verify recovery.

## Escalation

Prepare a private support summary with UTC window, impact, environment, minimal reproduction, expected and actual results, recent changes and relevant sanitized evidence. Keep identifiers needed by support in the approved private channel. Never send a ticket or upload an archive solely because a draft was requested.
