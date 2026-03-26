from env import Observation, Reward

def grade(initial: Observation, final: Observation, history: list) -> Reward:
    """Grading logic for the medium task."""
    score = 0.0
    times = [e.time.lower() for e in final.calendar]
    
    # Check 10 AM meeting
    if any("10 am" in t or "10:00" in t for t in times):
        score += 0.5
        
    # Check 12 PM meeting
    if any("12 pm" in t or "12:00" in t for t in times):
        score += 0.5
    
    if score == 1.0:
        return Reward(score=1.0, feedback="Successfully scheduled both meetings from emails.")
    elif score > 0:
        return Reward(score=score, feedback="Partially scheduled the correct events. Missed one.")
    else:
        return Reward(score=0.0, feedback="Failed to schedule correct events.")
