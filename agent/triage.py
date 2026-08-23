class TriageGenerator:

    def generate(self, referral, resident, household, events):

        household_summary = self._summarize_household(
            household
        )

        events_summary = self._summarize_events(
            events
        )

        recommendation = self._recommend_next_step(
            referral
        )

        return {
            "referral_id": referral["referral_id"],
            "resident_ref": referral["resident_ref"],
            "summary": referral["summary"],
            "requested_action": referral["requested_action"],
            "urgency": referral["urgency"],
            "household_summary": household_summary,
            "recent_events": events_summary,
            "recommended_next_step": recommendation
        }

    def _recommend_next_step(self, referral):

        action = referral["requested_action"].lower()

        if "address" in action:
            return (
                "Verify the new address against the available "
                "resident record and prepare the change for "
                "caseworker review."
            )

        if "award" in action:
            return (
                "Review the resident's award history and "
                "prepare a recommendation for caseworker review."
            )

        if "household" in action:
            return (
                "Review the reported household change against "
                "the current household record and prepare a "
                "recommendation for caseworker review."
            )

        if "explanatory" in action:
            return (
                "Review recent payment and case events and "
                "prepare an explanatory note for caseworker review."
            )

        if "income" in action:
            return (
                "Review the reported income change against "
                "available case information and prepare it "
                "for caseworker review."
            )

        if "contact" in action:
            return (
                "Review the contact history and prepare the "
                "appropriate contact follow-up for caseworker review."
            )

        if "triage note" in action:
            return (
                "Review the referral and available case history "
                "and prepare a concise triage note for the supervisor."
            )

        return (
            "Review the referral and available history and "
            "prepare the appropriate next step for caseworker review."
        )

    def _summarize_household(self, household):

        members = household.get(
            "household",
            []
        )

        if not members:
            return "No household members returned."

        summaries = []

        for member in members:

            name = member.get(
                "name",
                "Unknown"
            )

            relationship = member.get(
                "relationship",
                "Unknown"
            )

            date_of_birth = member.get(
                "date_of_birth",
                "Unknown"
            )

            summaries.append(
                f"{name} ({relationship}, DOB: {date_of_birth})"
            )

        return "; ".join(summaries)

    def _summarize_events(self, events):

        event_list = events.get(
            "events",
            []
        )

        if not event_list:
            return "No case events returned."

        summaries = []

        for event in event_list:

            event_date = event.get(
                "date",
                "Unknown"
            )

            event_type = event.get(
                "type",
                "Unknown"
            )

            detail = event.get(
                "detail",
                ""
            )

            summaries.append(
                f"{event_date}: {event_type} - {detail}"
            )

        return "; ".join(summaries)