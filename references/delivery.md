# Delivery and availability

## A hostname fails before HTTP

Compare the exact hostname and record type at the parent delegation, authoritative nameservers and affected recursive resolver. Include IPv6 when the failure depends on network. Separate a missing name (NXDOMAIN) from a successful empty answer for one type. For SERVFAIL compare the parent's DS with the active signer's DNSKEY and review [DNSSEC troubleshooting](https://developers.cloudflare.com/dns/dnssec/troubleshooting/). Preserve validation during a migration.

For a move, inventory mail and verification records as well as web hosts. Record NS, DS and TTLs before changing delegation. Establish which provider is authoritative for each child zone. Test a representative proxied and DNS-only name, mail and ownership checks. Reverting nameservers alone may leave a mismatched DS.

## A browser reports a certificate error

Separate browser-to-edge TLS from edge-to-origin TLS. Compare the actual hostname to the certificate SANs at the failing boundary, issuer, expiry and trust chain. A wildcard for *.example.com covers shop.example.com but does not cover api.shop.example.com. Check certificate activation and any corporate TLS inspection. With [Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/), verify the origin certificate against the expected hostname. Preserve validation while fixing chain, name or renewal.

## The page is slow or stale

Compare two identical anonymous GETs with the same cache key, encoding, region and request headers. Keep the browser cache out of this comparison. Record status, timing, CF-Cache-Status, Age and validators. Review [cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/).

- MISS followed by HIT supports cache reuse. A missing Age alone cannot identify the cause.
- For repeated MISS check query variation, cache key, TTL, eviction and serving location. For BYPASS or DYNAMIC inspect cache eligibility, rule matches, cookies and origin directives.
- For stale data compare browser freshness, shared cache freshness and application version. Verify isolation of personalized responses before expanding cache scope. Prefer a single affected URL for an authorized purge.
- For slow rendering split TTFB, discovery delay, download and render delay. Check the actual LCP element. Measure image resizing, font delivery or script deferral separately. Compare similar devices and confirm with real visitor metrics.

## Availability and failover

For [522](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/) correlate origin connection timeouts with listener health, load, network changes and firewall logs. A completed HTTP response at the edge does not establish that the application handled it.

For a failed [load balancer health check](https://developers.cloudflare.com/load-balancing/understand-basics/health-details/) compare protocol, Host, path, first status, redirect behavior, timeout and expected content. Compare regional observations with origin logs. Separate pool eligibility, endpoint selection and session affinity. Test independent sessions for distribution and a persistent session for affinity. Confirm spare capacity before any approved failover exercise. Restore the original topology and confirm recovery.
