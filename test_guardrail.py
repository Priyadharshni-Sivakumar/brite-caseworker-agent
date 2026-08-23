from agent.case_processor import CaseProcessor


processor = CaseProcessor()

referral = {
    "referral_id": "RF-2026-0412",
    "received_at": "2026-03-17T04:42:00",
    "resident_ref": "R-20500",
    "source": "Housing Options",
    "summary": "Resident reports rent arrears following reduction in hours. Requests review of award.",
    "requested_action": "Review award",
    "urgency": "Standard"
}

result = processor.process_referral(referral)

print(result)