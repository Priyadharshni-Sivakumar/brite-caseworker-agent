from agent.referral_loader import ReferralLoader
from agent.case_processor import CaseProcessor


def main():

    loader = ReferralLoader(
        "data/referral-queue.json"
    )

    referrals = loader.load()

    processor = CaseProcessor()

    print("=" * 60)
    print("BRITE CASEWORKER AGENT")
    print("=" * 60)

    print(f"\nTotal referrals: {len(referrals)}")

    for referral in referrals:

        print("\n" + "-" * 60)

        print(
            f"Referral: {referral['referral_id']}"
        )

        print(
            f"Resident: {referral['resident_ref']}"
        )

        print(
            f"Requested action: "
            f"{referral['requested_action']}"
        )

        # Process each referral independently.
        # If one referral fails, continue with the rest.
        try:

            result = processor.process_referral(
                referral
            )

        except Exception as error:

            result = {
                "referral_id": referral["referral_id"],
                "resident_ref": referral["resident_ref"],
                "status": "ERROR",
                "reason": (
                    "Referral could not be processed safely: "
                    f"{error}"
                ),
                "triage_note_generated": False,
                "action_taken": False
            }

        print(
            f"Status: {result['status']}"
        )

        print(
            f"Reason: {result['reason']}"
        )

        # Only display a triage note when the case
        # successfully passed all safety checks.
        if result["status"] == "TRIAGE_READY":

            print("\nTriage Note:")

            triage_note = result["triage_note"]

            print(
                f"Situation: "
                f"{triage_note['summary']}"
            )

            print(
                f"Requested action: "
                f"{triage_note['requested_action']}"
            )

            print(
                f"Urgency: "
                f"{triage_note['urgency']}"
            )

            print(
                f"Household: "
                f"{triage_note['household_summary']}"
            )

            print(
                f"Recent events: "
                f"{triage_note['recent_events']}"
            )

            print(
                f"Recommended next step: "
                f"{triage_note['recommended_next_step']}"
            )


if __name__ == "__main__":
    main()