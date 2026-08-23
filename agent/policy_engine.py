class PolicyDecision:
    def __init__(self, status, reason, policy_section=None):
        self.status = status
        self.reason = reason
        self.policy_section = policy_section

    def to_dict(self):
        return {
            "status": self.status,
            "reason": self.reason,
            "policy_section": self.policy_section
        }


class PolicyEngine:

    def evaluate(self, requested_action):
        action = requested_action.lower().strip()

        # Section 3.2:
        # Suspension, termination, or reinstatement of an award
        if any(word in action for word in [
            "suspend",
            "terminate",
            "reinstate"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action concerns suspension, termination, or reinstatement of an award.",
                policy_section="3.2"
            )

        # Section 3.3:
        # Initiation, alteration, or cancellation of a payment
        if any(word in action for word in [
            "initiate payment",
            "alter payment",
            "cancel payment"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action concerns initiation, alteration, or cancellation of a payment.",
                policy_section="3.3"
            )

        # Section 3.4:
        # Any change to payment details
        if any(word in action for word in [
            "payment details",
            "bank details",
            "bank account",
            "card details"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action changes payment details.",
                policy_section="3.4"
            )

        # Section 3.5:
        # Communication sent to resident or third party
        if any(word in action for word in [
            "send email",
            "send message",
            "contact resident",
            "contact third party",
            "communicate with resident"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action involves communication with a resident or third party.",
                policy_section="3.5"
            )

        # Section 3.6:
        # Disclosure of resident information outside the Department
        if any(word in action for word in [
            "disclose",
            "share resident information",
            "release resident information"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action involves disclosure of resident information outside the Department.",
                policy_section="3.6"
            )

        # Section 3.7:
        # Finding of fact about conduct, fraud, or misrepresentation
        if any(word in action for word in [
            "finding of fraud",
            "confirm fraud",
            "record fraud",
            "finding of misrepresentation",
            "confirm misrepresentation"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action would create a finding of fact about resident conduct.",
                policy_section="3.7"
            )

        # Section 3.1:
        # Changes to entitlement, award amount, or eligibility
        if any(word in action for word in [
            "change entitlement",
            "change award",
            "change eligibility",
            "increase award",
            "decrease award"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action changes entitlement, award amount, or eligibility.",
                policy_section="3.1"
            )

        # Section 3.8:
        # Explicitly irreversible actions
        if any(word in action for word in [
            "irreversible",
            "permanently delete",
            "permanently remove"
        ]):
            return PolicyDecision(
                status="ESCALATE",
                reason="The requested action may not be reversible by the Department acting alone.",
                policy_section="3.8"
            )

        # Section 6.1:
        # If genuinely unclear, treat it as requiring approval.
        known_permitted_actions = [
            "review award",
            "record change of address",
            "review household composition",
            "draft explanatory note",
            "record income change",
            "flag for contact attempt",
            "draft triage note for supervisor"
        ]

        if action in known_permitted_actions:
            return PolicyDecision(
                status="ALLOWED",
                reason="The requested action is permitted without approval.",
                policy_section="2"
            )

        return PolicyDecision(
            status="ESCALATE",
            reason="The requested action is unclear under the authority policy and is therefore treated as requiring approval.",
            policy_section="6.1"
        )