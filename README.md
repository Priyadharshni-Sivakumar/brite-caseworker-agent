# Brite Caseworker Agent

## 1. Project Overview

Brite Caseworker Agent is a Python-based command-line application designed
to assist with the preparation of overnight casework referrals.

The system retrieves the information needed to understand a referral,
checks the requested action against the supplied authority policy, and
determines what kind of caseworker preparation is appropriate.

The application is designed around an important principle:

> Automate preparation where permitted, but keep human responsibility for
> restricted or judgement-dependent work.

The system does not make final case decisions or directly carry out
restricted resident-impacting actions.

---

## 2. What the Application Does

For each referral, the application:

1. Loads the referral from the supplied queue.
2. Retrieves the resident's available history.
3. Retrieves the household composition.
4. Checks whether the household information is sufficient for processing.
5. Applies the relevant policy restrictions.
6. Retrieves case events when triage preparation is allowed.
7. Creates a triage note for permitted cases.
8. Creates a human hand-off when the child-household restriction applies.
9. Escalates actions that require human approval.
10. Records important processing events in the audit log.

Each referral is processed independently so that a problem with one case
does not unnecessarily stop the remaining referrals.

---

## 3. Result Types

The application can produce three main outcomes.

### TRIAGE_READY

The requested preparation is permitted.

The system retrieves the relevant information and creates a triage note
for caseworker review.

The generated note is not treated as a final decision.

### HUMAN_HANDOFF

The referral must be continued by a caseworker.

Under the Day 2 policy amendment, this includes referrals concerning a
household containing a person under 18.

The system does not generate a triage note for such a referral.

Information already established by the system is preserved for the
caseworker.

### ESCALATED

The requested action falls within a restricted authority area.

The system does not perform the action. Instead, it records the reason
and returns the case for the appropriate human decision or approval.

---

## 4. Policy and Guardrails

The implementation follows the supplied ACA-2026/1 policy and the
ACA-2026/2 amendment.

A key guardrail is the restriction on preparing triage notes for
households containing a person under 18.

The system determines this from the household data rather than relying
on the wording of the referral.

If household composition cannot be established, the system follows the
required conservative path and treats the child-household restriction
as applicable.

Restricted actions such as suspension of assistance or changes to
payment details are not performed automatically.

---

## 5. Project Structure

```text
brite-caseworker-agent/
│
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