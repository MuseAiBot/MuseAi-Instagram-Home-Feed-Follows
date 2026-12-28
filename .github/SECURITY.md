# Security Policy

## Reporting a vulnerability

Please report security issues privately. Do not open a public issue for a vulnerability, and do not post credentials, tokens, or private data anywhere in this repository.

Use GitHub's private vulnerability reporting for this repository:

1. Go to the repository's **Security** tab.
2. Choose **Report a vulnerability** (under "Private vulnerability reporting").
3. Describe the issue, where it is, and how to reproduce it. Redact any secret values; describe their location and type instead of quoting them.

If private vulnerability reporting is not available on the repository, open an issue that says only that you have a security report and asks for a private channel. Do not include the details in the public issue.

## What counts as a security issue here

- Any credential, token, cookie, or private data committed to this repository.
- Planner or documentation changes that would cause the daily follow cap, pacing rate, or stop rules to be exceeded silently.
- Instructions or code that evade Instagram limits, restrictions, checkpoints, CAPTCHAs, or rate limits.
- Collected username lists or other personal data published in the repository without authorization.

## Response

Reports are reviewed by the maintainer. Confirmed exposed secrets are removed and rotated; history rewriting alone is not treated as a fix for a leaked secret. Fixes land with a changelog entry in [CHANGELOG.md](CHANGELOG.md).

## Supported versions

Only the latest release is supported. This project is at v0.1.0 (2026-12-28).
