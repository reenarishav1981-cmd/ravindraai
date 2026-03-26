from env import Observation, Email, Event

def get_task() -> Observation:
    """
    Hard Task: Handle multi-step workflow with conflicting priorities.
    Goal: Schedule CEO emergency meeting at 2 PM, skip or shift the Coffee conflict, and categorize the Vendor email as 'Urgent'.
    """
    return Observation(
        inbox=[
            Email(id="e1", sender="ceo@company.com", subject="Emergency Board Meeting", body="Schedule an emergency meeting at 2 PM today."),
            Email(id="e2", sender="vendor@supply.com", subject="Invoice Overdue", body="Please pay the attached invoice by EOD."),
            Email(id="e3", sender="colleague@company.com", subject="Coffee?", body="Let's grab a coffee at 2 PM today. Will be fun.")
        ],
        calendar=[
            Event(id="cal1", title="Focus Time", time="2 PM") # Conflict!
        ]
    )
