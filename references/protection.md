# Application protection

## Attribute the decision

For a 403, 429 or challenge, start with the actual response and a successful comparison. Correlate time, hostname, method, normalized path and a request identifier in [Security Events](https://developers.cloudflare.com/waf/analytics/security-events/). Keep real identifiers private.

| Evidence | Interpretation | Next check |
| --- | --- | --- |
| Managed rule block | A specific rule matched | Capture rule name, rule ID, parent ruleset and action |
| Custom rule action | A configured condition matched | Review scope, priority and preceding exceptions |
| Rate limit | A counter crossed a threshold | Check grouping characteristics, window, response and duration |
| No matching event | Attribution remains open | Check sampling, period, zone, Access, Workers and application logs |

A Ray ID identifies a request for correlation. A rule ID identifies the decision logic. A ruleset ID groups rules. Do not infer the blocking service from a status or bot score alone.

## Handle unintended blocks

Reproduce the legitimate workflow with sanitized test data in an approved environment. Compare path, method, content type and user state. Review the [managed rules](https://developers.cloudflare.com/waf/managed-rules/) and [custom rules](https://developers.cloudflare.com/waf/custom-rules/) documentation. If an exception is warranted, propose the narrowest rule and request scope, an owner, expiry and regression test. Keep unrelated protections enabled. Check a legitimate request and an existing protected control after the change.

## Investigate a traffic spike

Compare the affected zone against the same period in a normal week. Check promotions, releases and automated clients. Break down requests by path, method, network, cache outcome and origin errors. Separate network saturation from application resource pressure. Review [DDoS protection](https://developers.cloudflare.com/ddos-protection/) events before adding overlapping rules.

For [rate limiting](https://developers.cloudflare.com/waf/rate-limiting-rules/) choose a counter that reflects actual clients. Shared IPs may group unrelated users. Estimate a threshold from normal bursts, document exceptions for approved automation and check successful transactions as well as blocked volume. Consider browser compatibility before proposing a challenge for APIs. Define when temporary mitigation ends.

## Filter Worker subrequests by source zone

First identify where the allowlist applies. An origin firewall allowing Cloudflare addresses does not identify a Worker. Confirm the request traverses the protected hostname. A matching IP or ASN Allow in [IP Access Rules](https://developers.cloudflare.com/waf/tools/ip-access-rules/) bypasses custom rules. Also check earlier Skip actions.

For a standard proxied hostname, match the [zone that initiated the subrequest](https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/cf.worker.upstream_zone/). Verify the zone separately from the proxy hostname. The field identifies neither an account nor an individual script. Scope a proposed Block rule to the affected destination, for example

```text
(http.host eq "api.example.org" and cf.worker.upstream_zone eq "example.com")
```

### Allow only selected Worker zones

Decide whether direct clients should still reach the host. Choose one Block expression instead of the single-zone block above. Include the site's own Worker zone if required. Nonmatches remain subject to other controls.

Keep direct access for a public endpoint by including the empty string.

```text
(http.host eq "api.example.org" and not cf.worker.upstream_zone in {"" "example.com" "example.net"})
```

For a Worker-only endpoint omit the empty string. Check direct health probes and webhooks before rollout. Retain application authentication.

```text
(http.host eq "api.example.org" and not cf.worker.upstream_zone in {"example.com" "example.net"})
```

On a standard hostname verify that both variants match an unlisted Worker and neither matches a listed one. Only the strict variant should match a direct client. Another hostname should remain unaffected.

### Regional exceptions and verification

For a cross-zone request to a regional hostname, the field can be empty. The public variant then misses unlisted Workers and the strict variant blocks listed ones too. Follow the [regional hostname example](https://developers.cloudflare.com/waf/custom-rules/use-cases/block-worker-subrequests/) for the conditional header check and Snippets limitation. On ordinary paths Cloudflare adds CF-Worker after WAF evaluation. A manually supplied header cannot establish identity.

Validate with an authorized Worker and a direct request to the same URL. Check a trusted integration too. Use Log if available before Block. Correlate the rule ID and action in Security Events. If a control matches unexpectedly, disable only the new rule and reassess scope.
