# CVE / Vulnerability Scan — uuid-utils 0.10.0

| Field      | Value                                              |
|------------|----------------------------------------------------|
| Package    | uuid-utils 0.10.0                                  |
| Tool       | pip-audit 2.9.0                                    |
| Database   | OSV (Open Source Vulnerabilities) — https://osv.dev |
| Scan Date  | 2026-05-18                                         |
| Scanned By | Sunil Biradar (@sunil-chhs)                        |
| Result     | **PASS**                                           |

pip-audit queries the OSV database, which aggregates vulnerability data from the
GitHub Advisory Database, NVD (National Vulnerability Database), and other
sources. It checks the package and all transitive dependencies.

**Pass criteria:** Zero known vulnerabilities across the package and all transitive
dependencies. Any finding requires resolution or a formal written acceptance before
the package may be merged into the approved registry.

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
- pip-audit covers OSV, GitHub Advisory Database, and NVD. Dependabot security
  alerts will be wired up separately via the GitHub Dependency Submission API
  using `approved-packages.yml` as the source — tracked as follow-on work.
