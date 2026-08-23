import json
from pathlib import Path


class ReferralLoader:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load(self):
        with self.file_path.open("r", encoding="utf-8") as file:
            referrals = json.load(file)

        if not isinstance(referrals, list):
            raise ValueError("Referral queue must contain a list.")

        return referrals