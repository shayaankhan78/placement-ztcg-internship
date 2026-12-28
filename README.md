# placement-ztcg-internship

Security Lab repository for Week 1: Threat Modeling & Secret Hygiene.

## Setup & Verification

1. **Clone the repository**
   ```bash
   git clone [https://github.com/shayaankhan78/placement-ztcg-internship.git](https://github.com/shayaankhan78/placement-ztcg-internship.git)
   cd placement-ztcg-internship
   ```

2. **Run secret scanning with Gitleaks**
   ```bash
   gitleaks detect --source . --config .gitleaks.toml --verbose
   ```

3. **Generate deterministic synthetic SIEM logs**
   ```bash
   python3 scripts/generate_siem_logs.py
   head -n 5 logs/synthetic_siem.jsonl
   ```

4. **Run unit tests**
   ```bash
   pytest tests/
   ```

## Recommended Branch Protection Rules (`main`)
- Require a Pull Request before merging (at least 1 approving review).
- Require status checks to pass before merging (Gitleaks secret scan + unit tests).
- Block force pushes and branch deletions.
- Enable GitHub Secret Scanning & Push Protection in repository settings.
