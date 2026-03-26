from env import Observation, Reward

def grade(initial: Observation, final: Observation, history: list) -> Reward:
    """Grading logic for the easy task."""
    if not final.inbox:
        return Reward(score=0.0, feedback="Failed: Inbox empty.")
    
    email = final.inbox[0]
    if email.category and "urgent" in email.category.lower():
        return Reward(score=1.0, feedback="Perfect! Boss email classified as Urgent.")
    else:
        return Reward(score=0.5, feedback="Task completed but classification incorrect. Expected 'Urgent'.")
