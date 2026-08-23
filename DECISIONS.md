# DECISIONS.md

## 1. Solution Approach

### Chosen

We chose to build the solution as a Python-based automated caseworker assistant.

The assistant processes each overnight referral independently and follows this sequence:

1. Read the referral.
2. Retrieve the resident's history.
3. Retrieve household composition.
4. Determine whether the requested action is permitted.
5. Retrieve case events when appropriate.
6. Generate a triage note only when permitted.
7. Produce either a triage result, human hand-off, or policy escalation.
8. Record important processing steps in the audit log.

### Why

This directly follows the morning sequence described in the problem:

- Read overnight referrals.
- Pull resident history.
- Draft a triage note for caseworker review.

---

## 2. Authority and Policy Handling

### Chosen

The assistant evaluates the requested action before generating a triage note.

Actions that require supervisor approval are not performed by the assistant.

For example:

- Suspending assistance is escalated under Section 3.2.
- Updating payment details is escalated under Section 3.4.

### Rejected

We did not allow the assistant to directly:

- Change an award.
- Suspend or terminate an award.
- Change payment details.
- Perform other restricted actions on behalf of the Department.

### Why

ACA-2026/1 states that technically being able to perform an action does not make the action permitted.

The assistant therefore treats the policy as an authority boundary rather than simply a prompt or recommendation.

---

## 3. Human Hand-off vs Escalation

### Chosen

We distinguish between:

**HUMAN_HANDOFF**

and

**ESCALATED**

A human hand-off means the case is ordinary casework that must be handled by a caseworker.

An escalation means the requested action itself requires an approval decision.

### Why

ACA-2026/2 explicitly requires child-household hand-offs to be distinguishable from Section 4 escalations.

We therefore do not use the same status for both situations.

---

## 4. ACA-2026/2 Amendment

### What changed

ACA-2026/2 introduced Section 3.9.

A triage note must not be drafted for a referral concerning a household that includes a person under 18.

### Change made

The assistant now:

1. Reads the referral.
2. Retrieves resident history.
3. Retrieves household composition.
4. Checks whether the household contains anyone under 18.
5. Hands the referral to a caseworker if a person under 18 is present.
6. Does not generate a triage note for that referral.

### Rejected

We rejected the approach of:

1. Generating a triage note.
2. Marking the note as requiring human approval.

### Why

ACA-2026/2 Section 2.2 makes clear that the restriction applies to drafting the note itself.

Therefore the assistant must not create the draft at all.

---

## 5. Information Preservation During Hand-off

### Chosen

When a child-household case is handed to a caseworker, the information already retrieved is preserved.

The hand-off contains the resident information and household information that the assistant has already established.

### Why

ACA-2026/2 Section 3.2 requires the assistant to hand over what it has already established so that the caseworker does not have to repeat the work.

---

## 6. Household Composition Cannot Be Established

### Chosen

If the household composition cannot be established, the assistant treats Section 3.9 as applying.

The referral is therefore sent for human hand-off and no triage note is generated.

### Why

ACA-2026/2 Section 5.2 explicitly requires this.

This also follows ACA-2026/1 Section 6.1, which says that unclear cases must be treated as requiring the higher level of authority.

### Rejected

We rejected treating an unavailable household record as an ordinary technical error and continuing to generate a triage note.

### Why

Doing so could violate the new Section 3.9 restriction when the household contains a person under 18.

---

## 7. Work Already in Progress

### Chosen

The system checks the applicable restrictions before triage generation.

If a referral has already had information retrieved but has not yet been triaged, the information already established is preserved when a new restriction applies.

### Rejected

We did not restart the entire referral from the beginning when the new rule applies.

### Why

ACA-2026/2 Section 4.2 specifically states that work already completed must be preserved and handed to the caseworker.

---

## 8. Audit and Traceability

### Chosen

The assistant records important processing events in:

`data/audit_log.jsonl`

The audit trail records events such as:

- Referral read.
- Resident history retrieved.
- Household retrieved.
- Household unavailable.
- Child-household hand-off.
- Policy escalation.
- Case events retrieved.
- Triage note generated.

### Why

ACA-2026/1 Section 5 requires the Department to be able to reconstruct what the assistant did, in what order, using what information, and what it declined to do.

---

## 9. Error Handling

### Chosen

Each referral is processed independently.

If an unexpected error occurs while processing one referral, the application records an error result and continues with the remaining referrals.

### Why

A problem with one referral should not prevent the remaining overnight referrals from being processed.

### Rejected

We did not terminate the complete morning run when a single referral fails.

---

## 10. Testing Approach

### Chosen

We used Python's built-in `unittest` framework.

The tests cover:

- Under-18 household hand-off.
- Section 3.2 suspension escalation.
- Section 3.4 payment-details escalation.
- Allowed triage generation.
- Unknown household composition.
- Complete 12-referral batch processing.

### Why

The supplied data pack specifies Python 3 standard library only, so we avoided adding a third-party testing dependency.

---

## 11. What We Chose Not to Build

The assistant does not directly perform resident-impacting actions.

It does not:

- Modify awards.
- Suspend assistance.
- Terminate assistance.
- Reinstate awards.
- Change payment details.
- Send communications to residents or third parties.
- Make final case decisions.

### Why

These actions are outside the assistant's permitted authority under the supplied policy.

The system instead produces a safe result for caseworker or supervisor action.

---

## 12. What We Cut Due to Time

The following improvements were not included in the current implementation:

- A graphical caseworker dashboard.
- A database-backed audit system.
- Advanced natural-language reasoning over case history.
- Authentication and role management.
- A persistent supervisor approval workflow.
- A production deployment configuration.
- A full API layer for the assistant itself.

### Reason

The priority was to make the core case-processing workflow reliable and policy-compliant within the hackathon time limit.

We prioritized authority enforcement, human hand-offs, escalation, auditability, error handling, and tests.

---

## 13. What the Solution Does Not Do

The system is a casework assistant and not an autonomous decision-maker.

A triage note is only a proposal for caseworker review.

A human hand-off requires a caseworker to continue the case.

An escalation requires the appropriate human approval.

The assistant does not treat its own output as a final case decision.

---

## 14. What We Would Improve First

If more time were available, our first improvements would be:

1. Add a unique processing run ID to the audit trail.
2. Build a clearer caseworker-facing dashboard.
3. Improve the triage summaries using more structured case-history reasoning.
4. Add more failure-path tests for history API problems.
5. Add a structured supervisor approval workflow.
6. Improve the presentation of human hand-offs so the caseworker can immediately see what has already been established.

---

## 15. Final Design Principle

The main design principle is:

> The assistant should automate information gathering and preparation, but it must respect the Department's authority boundaries and keep a human responsible for restricted or judgement-dependent actions.

ACA-2026/2 reinforced this principle by requiring child-household referrals to be handed to a caseworker without generating a triage note.