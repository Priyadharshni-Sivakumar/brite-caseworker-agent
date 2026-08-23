import unittest

from agent.referral_loader import ReferralLoader
from agent.case_processor import CaseProcessor


class TestBatchProcessing(unittest.TestCase):

    def test_all_referrals_are_processed(self):

        loader = ReferralLoader(
            "data/referral-queue.json"
        )

        referrals = loader.load()

        processor = CaseProcessor()

        results = []

        for referral in referrals:
            result = processor.process_referral(referral)
            results.append(result)

        self.assertEqual(
            len(results),
            12
        )

        for result in results:
            self.assertIn(
                result["status"],
                [
                    "HUMAN_HANDOFF",
                    "ESCALATED",
                    "TRIAGE_READY"
                ]
            )


if __name__ == "__main__":
    unittest.main()