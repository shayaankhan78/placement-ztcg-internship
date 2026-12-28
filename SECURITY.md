# Security Policy

## Scope
This policy covers the `placement-ztcg-internship` repository, including:
- Secret-scanning configurations (`.gitleaks.toml`, `.gitignore`)
- Synthetic telemetry generation scripts (`scripts/`)
- Associated unit tests (`tests/`)

**Out of Scope:** Third-party platforms, external APIs, and any automated denial-of-service (DoS) testing.

## Supported Versions
Only the latest commit on the `main` branch is actively maintained and supported for security fixes.

## Coordinated Vulnerability Disclosure
If you discover a security vulnerability, misconfiguration, or accidentally exposed secret:
1. **Do not** open a public GitHub issue or pull request detailing the exploit.
2. Submit a private report using **GitHub Security Advisories** ("Report a vulnerability" in the Security tab) or contact the repository maintainer directly.
3. Include a clear description, affected file/path, and minimal reproduction steps.

## Response SLAs
| Severity | Acknowledgement | Target Remediation |
| :--- | :--- | :--- |
| **Critical** (e.g., exposed secret) | Within 24 hours | Within 48 hours |
| **High** | Within 48 hours | Within 7 days |
| **Medium** | Within 3 business days | Within 14 days |
| **Low / Informational** | Within 5 business days | Next scheduled release |

## Safe Harbor
Good-faith security research conducted within the scope above will not result in adverse action.
