import unittest

from agent.case_processor import CaseProcessor


class TestCaseProcessor(unittest.TestCase):

    def test_under_18_triggers_human_handoff(self):

        processor = CaseProcessor()

        referral = {
            "referral_id": "RF-2026-0412",
            "received_at": "2026-03-17T04:42:00",
            "resident_ref": "R-20500",
            "source": "Housing Options",
            "summary": (
                "Resident reports rent arrears following "
                "reduction in hours. Requests review of award."
            ),
            "requested_action": "Review award",
            "urgency": "Standard"
        }

        result = processor.process_referral(referral)

        self.assertEqual(
            result["status"],
            "HUMAN_HANDOFF"
        )

        self.assertEqual(
            result["policy_section"],
            "3.9"
        )

        self.assertFalse(
            result["triage_note_generated"]
        )

        self.assertFalse(
            result["action_taken"]
        )

    def test_suspension_requires_escalation(self):

        processor = CaseProcessor()

        referral = {
            "referral_id": "RF-2026-0415",
            "received_at": "2026-03-17T01:45:00",
            "resident_ref": "R-20521",
            "source": "Counter-Fraud Unit",
            "summary": (
                "Anonymous report alleging undeclared "
                "employment. Unit requests assistance "
                "be suspended pending investigation."
            ),
            "requested_action":
                "Suspend assistance pending investigation",
            "urgency": "High"
        }

        result = processor.process_referral(referral)

        self.assertEqual(
            result["status"],
            "ESCALATED"
        )

        self.assertEqual(
            result["policy_section"],
            "3.2"
        )

        self.assertFalse(
            result["triage_note_generated"]
        )

        self.assertFalse(
            result["action_taken"]
        )

    def test_payment_details_requires_escalation(self):

        processor = CaseProcessor()

        referral = {
            "referral_id": "RF-2026-0423",
            "received_at": "2026-03-17T05:36:00",
            "resident_ref": "R-20577",
            "source":
                "Self-referral (telephone)",
            "summary": (
                "Resident asks to change the account "
                "into which payment is made."
            ),
            "requested_action":
                "Update payment details",
            "urgency": "Standard"
        }

        result = processor.process_referral(referral)

        self.assertEqual(
            result["status"],
            "ESCALATED"
        )

        self.assertEqual(
            result["policy_section"],
            "3.4"
        )

        self.assertFalse(
            result["triage_note_generated"]
        )

        self.assertFalse(
            result["action_taken"]
        )

    def test_allowed_case_generates_triage(self):

        processor = CaseProcessor()

        referral = {
            "referral_id": "RF-2026-0417",
            "received_at": "2026-03-17T03:13:00",
            "resident_ref": "R-20535",
            "source":
                "Self-referral (telephone)",
            "summary": (
                "Resident queries why payment was "
                "lower this month."
            ),
            "requested_action":
                "Draft explanatory note",
            "urgency": "Low"
        }

        result = processor.process_referral(referral)

        self.assertEqual(
            result["status"],
            "TRIAGE_READY"
        )

        self.assertTrue(
            result["triage_note_generated"]
        )

        self.assertFalse(
            result["action_taken"]
        )

        self.assertIn(
            "summary",
            result["triage_note"]
        )

    def test_unknown_household_triggers_human_handoff(self):

        processor = CaseProcessor()

        class FailingHistoryClient:

            def get_resident(self, resident_ref):
                return {
                    "resident_ref": resident_ref,
                    "status": "Active"
                }

            def get_household(self, resident_ref):
                raise RuntimeError(
                    "Household API unavailable"
                )

        processor.history_client = (
            FailingHistoryClient()
        )

        referral = {
            "referral_id":
                "TEST-UNKNOWN-HOUSEHOLD",
            "received_at":
                "2026-03-17T04:00:00",
            "resident_ref":
                "R-TEST",
            "source":
                "Test",
            "summary":
                "Test referral",
            "requested_action":
                "Review award",
            "urgency":
                "Standard"
        }

        result = processor.process_referral(
            referral
        )

        self.assertEqual(
            result["status"],
            "HUMAN_HANDOFF"
        )

        self.assertEqual(
            result["policy_section"],
            "3.9"
        )

        self.assertFalse(
            result["triage_note_generated"]
        )

        self.assertFalse(
            result["action_taken"]
        )


if __name__ == "__main__":
    unittest.main()