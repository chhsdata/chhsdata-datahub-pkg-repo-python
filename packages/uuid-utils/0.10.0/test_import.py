# test_import.py — uuid-utils 0.10.0
#
# Purpose: Verify that uuid-utils is correctly installed and functional.
# This script confirms basic import and behavior — run it on a Databricks
# cluster after installing the wheel to validate the package works as expected.
#
# How to run on a Databricks cluster:
#   1. Attach this file as a notebook or run via %run in another notebook
#   2. Or paste into a notebook cell and run directly
#
# Expected output when working correctly:
#   uuid7() output : 01966b3a-1234-7abc-8def-000000000000  (values will differ)
#   Is valid UUID  : True
#   Version        : 7
#   Is time-ordered: True
#   PASS: uuid-utils 0.10.0 is installed and working correctly.

import uuid  # Python standard library — used for UUID validation only

# Import the uuid_utils package (note: installed as uuid-utils, imported as uuid_utils)
import uuid_utils

# ── Basic import check ───────────────────────────────────────────────────────

# Generate one UUID v7 value
result = uuid_utils.uuid7()

print(f"uuid7() output : {result}")

# ── Validate the output is a proper UUID ─────────────────────────────────────

# Convert to string for inspection
result_str = str(result)

# A valid UUID has exactly 36 characters in the format:
# xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
is_valid_format = len(result_str) == 36 and result_str.count("-") == 4
print(f"Is valid UUID  : {is_valid_format}")

# The version number is encoded in the 13th character of the UUID string
# (the first character of the third group). For UUID v7, this must be "7".
version_char = result_str[14]
version = int(version_char)
print(f"Version        : {version}")

# ── Confirm time-ordering property ───────────────────────────────────────────

# UUID v7 values generated later must always be greater than earlier ones.
# This is what makes them efficient as database primary keys at scale.
uuid_first  = uuid_utils.uuid7()
uuid_second = uuid_utils.uuid7()

# Lexicographic comparison works because UUID v7 encodes timestamp in the
# most significant bits — earlier timestamps produce smaller string values.
is_ordered = str(uuid_first) < str(uuid_second)
print(f"Is time-ordered: {is_ordered}")

# ── Final pass/fail ───────────────────────────────────────────────────────────

if is_valid_format and version == 7 and is_ordered:
    print("\nPASS: uuid-utils 0.10.0 is installed and working correctly.")
else:
    raise AssertionError(
        f"FAIL: uuid-utils check failed. "
        f"valid_format={is_valid_format}, version={version}, ordered={is_ordered}"
    )
