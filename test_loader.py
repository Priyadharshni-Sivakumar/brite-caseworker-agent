from agent.referral_loader import ReferralLoader


loader = ReferralLoader("data/referral-queue.json")

referrals = loader.load()

print(f"Total referrals: {len(referrals)}")

for referral in referrals:
    print(
        referral["referral_id"],
        "->",
        referral["resident_ref"],
        "->",
        referral["requested_action"]
    )