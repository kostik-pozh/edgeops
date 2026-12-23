# EdgeOps

An independent Codex skill for use with Cloudflare services. It helps trace a failed request, plan changes and decide what would prove a fix worked. English and Russian are supported.

This project is independent and has no affiliation with or endorsement from Cloudflare, Inc. Cloudflare and its product names belong to their respective owners.

## Install

Review the files, then copy this repository's contents into a new directory named `edgeops` under `$CODEX_HOME/skills` (by default `~/.codex/skills`). Start a new session. No API credentials or network access are required for the bundled parser.

## Try it

- `$edgeops Compare a 403 from the edge with a 403 from the application. What evidence would distinguish them?`
- `$edgeops Почему у одного пользователя старая версия страницы после очистки кеша CDN?`
- `$edgeops Review a proposed DNS migration for a storefront. Include a mail check and a rollback plan.`

Read [SKILL.md](SKILL.md) for the workflow. The four guides cover delivery, application protection, connectivity and controlled changes. They link to public vendor documentation. The skill does not provide API access or change infrastructure by itself.

## Offline header summary

With Python 3.9 or newer, run this from the project root using synthetic data.

```sh
printf 'HTTP/2 200\r\nCF-Cache-Status: HIT\r\nAge: 12\r\n\r\n' | python3 scripts/headers.py
```

The output contains status 200, cache HIT and age_seconds 12. Supply response header blocks only. The parser is not a HAR sanitizer or a validation of origin health.

Run `python3 -B -m unittest discover -s tests` for offline tests. See [SECURITY.md](SECURITY.md) before sharing examples.

## License

EdgeOps is available under the [MIT License](LICENSE).
