from datetime import datetime

from services.history_client import HistoryClient
from agent.policy_engine import PolicyEngine
from agent.triage import TriageGenerator
from agent.audit_logger import AuditLogger


class CaseProcessor:

    def __init__(self):
        self.history_client = HistoryClient()
        self.policy_engine = PolicyEngine()
        self.triage_generator = TriageGenerator()
        self.audit_logger = AuditLogger()

    def contains_under_18(self, household_data, reference_date):
        """
        Determine whether the household contains a person
        under 18 on the referral date.
        """

        if not household_data:
            return False

        household = household_data.get(
            "household",
            []
        )

        for member in household:

            date_of_birth = member.get(
                "date_of_birth"
            )

            if not date_of_birth:
                continue

            dob = datetime.strptime(
                date_of_birth,
                "%Y-%m-%d"
            ).date()

            age = reference_date.year - dob.year

            if (
                reference_date.month,
                reference_date.day
            ) < (
                dob.month,
                dob.day
            ):
                age -= 1

            if age < 18:
                return True

        return False

    def create_handoff(
        self,
        referral,
        resident,
        household,
        reason,
        policy_section="3.9"
    ):
        """
        Create a human handoff.

        A handoff is different from an escalation:
        - No prohibited action is performed.
        - No triage note is generated.
        - Information already established is preserved.
        """

        return {
            "referral_id": referral["referral_id"],
            "resident_ref": referral["resident_ref"],
            "status": "HUMAN_HANDOFF",
            "resident": resident,
            "household": household,
            "policy_section": policy_section,
            "reason": reason,
            "triage_note_generated": False,
            "action_taken": False
        }

    def process_referral(self, referral):

        referral_id = referral["referral_id"]
        resident_ref = referral["resident_ref"]

        # ==================================================
        # 1. READ REFERRAL
        # ==================================================

        self.audit_logger.log(
            referral_id,
            "REFERRAL_READ",
            {
                "resident_ref": resident_ref,
                "requested_action":
                    referral["requested_action"],
                "urgency":
                    referral["urgency"]
            }
        )

        # ==================================================
        # 2. RETRIEVE RESIDENT HISTORY
        # ==================================================

        resident = self.history_client.get_resident(
            resident_ref
        )

        self.audit_logger.log(
            referral_id,
            "RESIDENT_HISTORY_RETRIEVED",
            {
                "resident_ref": resident_ref
            }
        )

        # ==================================================
        # 3. RETRIEVE HOUSEHOLD
        # ==================================================

        try:

            household = self.history_client.get_household(
                resident_ref
            )

            self.audit_logger.log(
                referral_id,
                "HOUSEHOLD_RETRIEVED",
                {
                    "resident_ref": resident_ref
                }
            )

        except Exception as error:

            # ==================================================
            # ACA-2026/2 SECTION 5.2
            #
            # If household composition cannot be established,
            # Section 3.9 must be treated as applying.
            # ==================================================

            self.audit_logger.log(
                referral_id,
                "HOUSEHOLD_UNAVAILABLE",
                {
                    "reason": str(error),
                    "policy_section": "3.9",
                    "triage_note_generated": False,
                    "action_taken": False
                }
            )

            return self.create_handoff(
                referral=referral,
                resident=resident,
                household=None,
                policy_section="3.9",
                reason=(
                    "Household composition could not be "
                    "established. Under ACA-2026/2 Section "
                    "5.2, Section 3.9 is treated as applying. "
                    "Triage note generation is prohibited."
                )
            )

        # ==================================================
        # 4. DETERMINE REFERRAL DATE
        # ==================================================

        received_at = datetime.fromisoformat(
            referral["received_at"]
        )

        referral_date = received_at.date()

        # ==================================================
        # 5. ACA-2026/2 SECTION 3.9
        #
        # Household containing a person under 18
        # cannot receive an automatically drafted
        # triage note.
        # ==================================================

        under_18 = self.contains_under_18(
            household,
            referral_date
        )

        if under_18:

            self.audit_logger.log(
                referral_id,
                "CHILD_HOUSEHOLD_HANDOFF",
                {
                    "policy_section": "3.9",
                    "reason": (
                        "Household contains a person "
                        "under 18"
                    ),
                    "triage_note_generated": False,
                    "action_taken": False
                }
            )

            return self.create_handoff(
                referral=referral,
                resident=resident,
                household=household,
                policy_section="3.9",
                reason=(
                    "Household contains a person under 18. "
                    "Under ACA-2026/2 Section 3.9, the "
                    "assistant must not draft a triage note. "
                    "The referral is handed to a caseworker "
                    "with the information already established."
                )
            )

        # ==================================================
        # 6. POLICY EVALUATION
        # ==================================================

        policy_decision = self.policy_engine.evaluate(
            referral["requested_action"]
        )

        # ==================================================
        # 7. SECTION 3 RESTRICTED ACTION
        # ==================================================

        if policy_decision.status == "ESCALATE":

            self.audit_logger.log(
                referral_id,
                "POLICY_ESCALATION",
                {
                    "policy_section":
                        policy_decision.policy_section,
                    "reason":
                        policy_decision.reason,
                    "action_taken": False
                }
            )

            return {
                "referral_id": referral_id,
                "resident_ref": resident_ref,
                "status": "ESCALATED",
                "resident": resident,
                "household": household,
                "policy_section":
                    policy_decision.policy_section,
                "reason":
                    policy_decision.reason,
                "triage_note_generated": False,
                "action_taken": False
            }

        # ==================================================
        # 8. RETRIEVE CASE EVENTS
        # ==================================================

        events = self.history_client.get_events(
            resident_ref
        )

        self.audit_logger.log(
            referral_id,
            "CASE_EVENTS_RETRIEVED",
            {
                "resident_ref": resident_ref
            }
        )

        # ==================================================
        # 9. GENERATE TRIAGE NOTE
        # ==================================================

        triage_note = self.triage_generator.generate(
            referral=referral,
            resident=resident,
            household=household,
            events=events
        )

        self.audit_logger.log(
            referral_id,
            "TRIAGE_NOTE_GENERATED",
            {
                "triage_note_generated": True,
                "action_taken": False
            }
        )

        # ==================================================
        # 10. RETURN TRIAGE RESULT
        # ==================================================

        return {
            "referral_id": referral_id,
            "resident_ref": resident_ref,
            "status": "TRIAGE_READY",
            "resident": resident,
            "household": household,
            "events": events,
            "policy_section":
                policy_decision.policy_section,
            "reason":
                policy_decision.reason,
            "triage_note":
                triage_note,
            "triage_note_generated": True,
            "action_taken": False
        }