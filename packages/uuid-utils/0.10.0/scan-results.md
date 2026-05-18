# CVE / Vulnerability Scan — uuid-utils 0.10.0

| Field      | Value                                              |
|------------|----------------------------------------------------|
| Package    | uuid-utils 0.10.0                                  |
| Tool       | pip-audit 2.9.0                                    |
| Database   | OSV (Open Source Vulnerabilities) — https://osv.dev |
| Scan Date  | 2026-05-18                                         |
| Scanned By | CDII DataHub Platform Team                         |
| Result     | **PASS**                                           |

pip-audit queries the OSV database, which aggregates vulnerability data from the
GitHub Advisory Database, NVD (National Vulnerability Database), and other
sources. It checks the package and all transitive dependencies.

---

## Findings

| Check                        | Result |
|------------------------------|--------|
| Vulnerabilities found        | 0      |
| Transitive dependencies      | 0      |
| Suggested fixes              | 0      |

---

## Commands Used

```bash
pip3 install pip-audit

echo "uuid-utils==0.10.0" > requirements.txt
pip-audit -r requirements.txt
```

---

## Raw Output

```
No known vulnerabilities found
```

## JSON Output

```json
{
  "dependencies": [
    {
      "name": "uuid-utils",
      "version": "0.10.0",
      "vulns": []
    }
  ],
  "fixes": []
}
```

---

## Notes

- uuid-utils has no Python dependencies. The Rust extension is compiled into the
  wheel binary and does not appear as a separately auditable package. This is
  expected behavior for Rust-based Python extensions.
- pip-audit covers OSV, GitHub Advisory Database, and NVD. For additional
  assurance, GitHub's dependency scanning (Dependabot) will also run
  automatically when `test_import.py` is committed to the repository.
