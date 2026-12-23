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
