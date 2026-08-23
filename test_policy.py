from agent.policy_engine import PolicyEngine


engine = PolicyEngine()


test_actions = [
    "Review award",
    "Suspend assistance pending investigation",
    "Update payment details",
    "Record change of address",
    "Draft explanatory note",
    "Review household composition",
    "Flag for contact attempt",
    "Draft triage note for supervisor"
]


for action in test_actions:
    result = engine.evaluate(action)

    print("\nAction:", action)
    print("Decision:", result.to_dict())