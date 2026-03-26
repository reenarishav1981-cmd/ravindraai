from env import Observation, Email

def get_task() -> Observation:
    """
    Easy Task: Single email classification.
    Goal: Categorize the incoming email from the boss as 'Urgent'.
    """
    return Observation(
        inbox=[
            Email(id="e1", sender="boss@company.com", subject="URGENT: Project Update", body="I need the final report ASAP.")
        ],
        calendar=[]
    )
