# Identity, routing and mail

## One application fails

Draw the actual path before selecting logs. For a published application, separate client DNS, edge policy, connector and local service. For private routing include endpoint enrollment, split tunnel selection, private DNS and route ownership.

- For [Access](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/) compare the matched application hostname and path, login identity, IdP group, device posture and session lifetime. A successful login proves authentication only.
- For [Gateway](https://developers.cloudflare.com/cloudflare-one/traffic-policies/) identify which DNS, network or HTTP policy acted. Compare the affected user's client profile, resolver and route with a working device. For a blocked upload correlate the HTTP event and data protection decision using synthetic files.
- For [Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/troubleshoot-tunnels/common-errors/) distinguish a missing healthy connector from an unreachable service behind a healthy connector. Check published hostname mapping and local scheme, port and certificate from the connector's network namespace. A running process is insufficient evidence of end-to-end availability.

If every private app fails for a single user, start with enrollment and routing. If one app fails for everyone after a release, prioritize its policy, connector mapping and service deployment. Keep a working session available during an authorized identity policy change.

## Site networks

Clarify whether the goal is inter-site routing with [Cloudflare WAN](https://developers.cloudflare.com/cloudflare-wan/) or protection of public prefixes with [Magic Transit](https://developers.cloudflare.com/magic-transit/). Map both traffic directions, ownership, advertised prefixes and preferred routes. Check GRE or IPsec tunnel health separately from routes. For BGP distinguish a session being established from a prefix being accepted and installed. For large transfers that stall compare effective MTU and encapsulation overhead. Never change route advertisements to diagnose an observation-only request.

## Email security

Map the actual [mail flow](https://developers.cloudflare.com/cloudflare-one/email-security/) and identify whether evaluation occurs on a copy, inline or after delivery. Use synthetic mail for pilots. Compare receipt, verdict, delivery and remediation timestamps. Confirm the handling of legitimate mail and rollback routing before proposing a wider rollout. Keep message bodies, addresses and attachments private.
