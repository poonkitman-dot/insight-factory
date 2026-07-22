# Security Policy

## Secrets

Insight Factory treats cookies, API keys, OAuth credentials and browser-session data as secrets.

- Never commit secrets or paste them into prompts, issues, reports or HTML files.
- Prefer official OAuth/API access and minimum scopes.
- Pass local credentials through environment variables or the operating-system keychain.
- Keep local source configuration in `config/sources.toml`; it is ignored by Git.
- If a credential was exposed, revoke and rotate it before continuing.

The included validation command checks common secret patterns and absolute home-directory paths:

```bash
python3 scripts/validate_project.py
```

It is a guardrail, not a replacement for reviewing the staged diff before publishing.

## Responsible collection

Respect platform terms, robots rules, rate limits, copyright and privacy. Collect public information needed for the stated research or content purpose. Do not bypass access controls or export browser cookies.

## Reporting a vulnerability

Please report vulnerabilities privately to the repository maintainer rather than posting credentials in a public issue.
