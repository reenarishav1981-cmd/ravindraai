from pydantic import BaseModel, Field
from typing import List, Optional

class Email(BaseModel):
    id: str
    sender: str
    subject: str
    body: str
    category: Optional[str] = None

class Event(BaseModel):
    id: str
    title: str
    time: str

class Observation(BaseModel):
    inbox: List[Email]
    calendar: List[Event]
    done: bool = False

class Action(BaseModel):
    action_type: str = Field(..., description="'classify', 'schedule', 'delete', 'flag', or 'done'")
    email_id: Optional[str] = None
    category: Optional[str] = None
    event_title: Optional[str] = None
    event_time: Optional[str] = None

class Reward(BaseModel):
    score: float
    feedback: str

class OpenEnv:
    """
    OpenEnv Specification Environment for Email + Task Assistant
    Implements reset(), step(action), and state() methods.
    """
    def __init__(self):
        self.obs: Optional[Observation] = None
        self.history: List[Action] = []

    def reset(self, initial_obs: Observation) -> Observation:
        self.obs = initial_obs
        self.history = []
        return self.obs

    def step(self, action: Action) -> tuple[Observation, Reward, bool]:
        """
        Takes an action and updates the environment state.
        Returns Observation, Reward (partial/step-level), and done boolean.
        """
        if not self.obs:
            raise ValueError("Environment not initialized. Call reset() first.")

        if action.action_type == "classify":
            for email in self.obs.inbox:
                if email.id == action.email_id:
                    email.category = action.category
        elif action.action_type == "schedule":
            self.obs.calendar.append(Event(
                id=f"evt_{len(self.obs.calendar)}",
                title=action.event_title or "Meeting",
                time=action.event_time or "12:00"
            ))
        elif action.action_type == "delete":
            self.obs.inbox = [e for e in self.obs.inbox if e.id != action.email_id]
        elif action.action_type == "flag":
            for email in self.obs.inbox:
                if email.id == action.email_id:
                    email.category = "Flagged"
        elif action.action_type == "done":
            self.obs.done = True
            
        self.history.append(action)
        
        # Intermediate step-level reward
        reward = Reward(score=0.0, feedback=f"Action '{action.action_type}' recorded.")
        return self.obs, reward, self.obs.done

    def state(self) -> Observation:
        return self.obs
