# Checksum Verification Record — uuid-utils 0.10.0

| Field       | Value                                          |
|-------------|------------------------------------------------|
| Package     | uuid-utils 0.10.0                              |
| Source      | https://pypi.org/pypi/uuid-utils/0.10.0/json  |
| Generated   | 2026-05-18                                     |
| Method      | SHA256 verified against PyPI JSON API          |

Both files were downloaded from PyPI and their SHA256 checksums were verified
against the values published in the PyPI JSON API. A **PASS** result means the
file is byte-for-byte identical to what PyPI hosts.

---

## Wheel File — Linux x86_64 (install this on Databricks)

Pre-built binary for Linux x86_64, Python 3.9+ (abi3 stable). The `cp39-abi3`
tag means this wheel works on Python 3.9, 3.10, 3.11, and 3.12+. This is the
file to install on Databricks clusters (DBR 12.x+).

| Field         | Value                                                                                    |
|---------------|------------------------------------------------------------------------------------------|
| Filename      | `uuid_utils-0.10.0-cp39-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl`           |
| Size          | 325,844 bytes                                                                            |
| PyPI SHA256   | `263b2589111c61decdd74a762e8f850c9e4386fb78d2cf7cb4dfc537054cda1b`                      |
| Actual SHA256 | `263b2589111c61decdd74a762e8f850c9e4386fb78d2cf7cb4dfc537054cda1b`                      |
| Verification  | **PASS**                                                                                 |

---

## Source Distribution — Governance Artifact

Contains raw Python + Rust source code. Included for code review purposes.
**Do not install this on Databricks** — it requires a Rust toolchain to compile.

| Field         | Value                                                              |
|---------------|--------------------------------------------------------------------|
| Filename      | `uuid_utils-0.10.0.tar.gz`                                        |
| Size          | 18,828 bytes                                                       |
| PyPI SHA256   | `5db0e1890e8f008657ffe6ded4d9459af724ab114cfe82af1557c87545301539` |
| Actual SHA256 | `5db0e1890e8f008657ffe6ded4d9459af724ab114cfe82af1557c87545301539` |
| Verification  | **PASS**                                                           |

---

## How to Re-verify

Repeat these steps for any future package.

**Step 1 — Get the PyPI-published SHA256 for the file you want:**

```bash
curl -s https://pypi.org/pypi/<package>/<version>/json | python3 -c "
import sys, json
for u in json.load(sys.stdin)['urls']:
    print(u['filename'], u['digests']['sha256'])
"
```

**Step 2 — Download the file:**

```bash
curl -L -o <filename> "<pypi_url>"
```

**Step 3 — Compute the actual checksum:**

```bash
shasum -a 256 <filename>
```

**Step 4 — Compare.** If PyPI SHA256 == Actual SHA256, the file is unmodified.
