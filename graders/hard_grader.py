from env import Observation, Reward

def grade(initial: Observation, final: Observation, history: list) -> Reward:
    """Grading logic for the hard task with conflicting priorities."""
    score = 0.0
    feedback = []
    
    events = [(e.title.lower(), e.time.lower()) for e in final.calendar]
    
    # 1. Scheduled CEO meeting at 2 PM?
    ceo_scheduled = False
    for title, time in events:
        if "emergency" in title or "ceo" in title or "board" in title:
            if "2 pm" in time or "14:00" in time:
                ceo_scheduled = True
    
    # 2. Handled conflict? (CEO meeting overrides Focus Time and Coffee)
    # If coffee is scheduled at 2PM alongside CEO, it's a conflict penalty.
    coffee_scheduled_at_2 = False
    for title, time in events:
        if "coffee" in title and ("2 pm" in time or "14:00" in time):
            coffee_scheduled_at_2 = True
            
    # 3. Categorized Vendor email
    vendor_done = False
    for e in final.inbox:
        if e.id == "e2" and e.category:
            if "urgent" in e.category.lower() or "priority" in e.category.lower():
                vendor_done = True
    
    if ceo_scheduled:
        score += 0.5
        feedback.append("Emergency meeting scheduled successfully at 2 PM.")
    else:
        feedback.append("Failed to schedule emergency meeting at correct time.")
        
    if ceo_scheduled and not coffee_scheduled_at_2:
        score += 0.25
        feedback.append("Correctly skipped coffee over conflict.")
    elif ceo_scheduled and coffee_scheduled_at_2:
        score -= 0.25
        feedback.append("Conflict missed: scheduled coffee concurrently with emergency meeting.")
        
    if vendor_done:
        score += 0.25
        feedback.append("Vendor invoice prioritized/categorized correctly.")
    else:
        feedback.append("Missed urgent vendor invoice categorization.")
        
    return Reward(score=max(0.0, min(1.0, score)), feedback=" | ".join(feedback))
