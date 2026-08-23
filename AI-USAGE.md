# AI-USAGE.md

## AI Usage Declaration

AI tools were used during development of this hackathon solution as an
assistance and development aid.

## How AI Was Used

AI assistance was used for:

- Explaining the supplied problem requirements.
- Breaking the implementation into smaller development steps.
- Suggesting Python code structure.
- Helping identify and debug Python errors.
- Suggesting unit test cases.
- Reviewing the implementation against the supplied authority policy.
- Helping reason about the ACA-2026/2 amendment.
- Improving documentation structure.

## Human Responsibility

The project was developed and tested by the participant.

The participant:

- Created and managed the project environment.
- Ran the History API.
- Inspected the supplied referral data.
- Read and interpreted the supplied authority policies.
- Ran the application locally.
- Tested the implementation.
- Investigated and fixed runtime errors.
- Verified the automated test results.
- Decided which implementation approach to use.
- Decided which features to include or exclude.

AI suggestions were reviewed and adapted before being incorporated into
the project.

## Policy Interpretation

The supplied Brite policy documents were treated as the authoritative
source for the casework rules.

The implementation decisions were based on the requirements in:

- ACA-2026/1
- ACA-2026/2
- The supplied Problem 5 README and data pack

## Testing

The solution was tested locally using Python's built-in `unittest`
framework.

The tests cover:

- Under-18 human hand-off.
- Suspension escalation.
- Payment-details escalation.
- Allowed triage generation.
- Unknown household composition.
- Complete referral batch processing.

## AI Limitations

AI assistance was not treated as an authority for determining whether a
casework action was permitted.

Where policy requirements were involved, the supplied Brite policy
documents were treated as the source of truth.

## Final Responsibility

The participant is responsible for the final code, testing, policy
interpretation, documentation, and submitted solution.