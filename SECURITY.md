# Security Policy

## Supported Versions

We aim to keep the `main` branch secure. Please use the latest commit from `main`.

## Reporting a Vulnerability

If you discover a security vulnerability:

- Do not open a public issue.
- Email: security@invalid.example (replace with your contact) or open a private security advisory in GitHub.
- Provide steps to reproduce and potential impact.

We will acknowledge your report within 72 hours and provide a remediation plan.

## Secret Management

- Do not commit secrets, API keys, or credentials.
- Use environment variables or GitHub Secrets for CI.
- `.env` and `.env.txt` are ignored by `.gitignore`.

## Dependency Security

- Dependabot is enabled (`.github/dependabot.yml`).
- Code scanning via CodeQL is configured.
- CI runs `pip-audit` for known vulnerabilities.

## Supply Chain

- Pin critical tooling versions in CI where possible.
- Review third-party contributions and PRs.

