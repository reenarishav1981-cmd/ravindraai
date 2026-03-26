from env import Observation, Observation

def get_task() -> Observation:
    """
    Medium Task: Schedule multiple events from emails.
    Goal: Read two emails and schedule meetings at 10 AM and 12 PM.
    """
    from env import Email
    return Observation(
        inbox=[
            Email(id="e1", sender="client@tech.com", subject="Meeting Setup", body="Let's meet tomorrow at 10 AM regarding the deployment."),
            Email(id="e2", sender="hr@company.com", subject="Team Lunch", body="We are doing a team lunch tomorrow at 12 PM. Mark your calendar.")
        ],
        calendar=[]
    )
