# Brite Caseworker Agent

## Overview

The Brite Caseworker Agent automates the morning preparation of overnight
casework referrals.

For each referral, the assistant:

1. Reads the referral.
2. Retrieves resident history.
3. Retrieves household composition.
4. Applies the supplied authority policy.
5. Retrieves case events when appropriate.
6. Generates a triage note when permitted.
7. Produces a human hand-off or policy escalation when required.
8. Records important processing steps in the audit log.

The assistant does not perform restricted resident-impacting actions.

## Requirements

- Python 3.12 or compatible Python 3 version.
- No third-party Python packages are required.
- The supplied History API must be running locally.

## Project Structure

```text
brite-caseworker-agent/
├── agent/
│   ├── audit_logger.py
│   ├── case_processor.py
│   ├── policy_engine.py
│   ├── referral_loader.py
│   └── triage.py
│
├── services/
│   ├── history_client.py
│   ├── history_service.py
│   └── _history_data.json
│
├── data/
│   ├── referral-queue.json
│   └── audit_log.jsonl
│
├── tests/
│   ├── test_case_processor.py
│   └── test_batch.py
│
├── app.py
├── test_guardrail.py
├── test_loader.py
├── test_policy.py
├── DECISIONS.md
├── AI-USAGE.md
├── README.md
└── .gitignore