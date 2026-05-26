# Security Policy

## Scope

RedSim is an **educational simulation framework**. It does not execute real offensive actions against any system. All task processing is local and simulated.

If you find a vulnerability in the API itself (authentication bypass, injection, information disclosure, etc.), please report it responsibly.

## Supported versions

| Version | Supported |
|---|---|
| 2.x | Yes |
| 1.x | No |

## Reporting a vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Send a private report to:

- GitHub Security Advisories: [Report a vulnerability](https://github.com/vianakaique12/redsim/security/advisories/new)
- Email: vianakaique4@gmail.com

Include in your report:

1. Description of the vulnerability
2. Steps to reproduce
3. Potential impact
4. Suggested fix (optional)

You will receive an acknowledgement within 72 hours. Confirmed vulnerabilities will be patched and disclosed publicly after a fix is available.

## Security controls in this project

- Bearer token authentication with minimum 32-character enforcement
- Input validation via Pydantic models
- Per-IP rate limiting
- Correlation ID traceability on all requests
- Structured JSON logging (SIEM-compatible)
- AES-GCM crypto provider for any sensitive payload handling
- No real offensive tooling is executed — simulation only

## Out of scope

- Vulnerabilities in dependencies (report to the upstream maintainers)
- Issues in your own deployment configuration
- Rate limiting bypass via legitimate distributed traffic
