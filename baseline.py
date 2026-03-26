import os
import json
from openai import OpenAI
from env import OpenEnv, Action, Observation

# Initialize OpenAI client (requires OPENAI_API_KEY environment variable)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "dummy-key-for-local"))

def run_agent(env: OpenEnv, max_steps: int = 7):
    """
    Baseline AI agent (GPT-4o) that reads the Observation and decides actions in the OpenEnv.
    """
    messages = [
        {
            "role": "system",
            "content": (
                "You are an intelligent Assistant AI. Your job is to read emails, schedule events, "
                "and manage a calendar. Answer with a JSON matching this exact structure:\n"
                "{\n"
                "  \"action_type\": \"classify\" | \"schedule\" | \"delete\" | \"flag\" | \"done\",\n"
                "  \"email_id\": \"string (optional)\",\n"
                "  \"category\": \"string (optional, e.g., 'Urgent')\",\n"
                "  \"event_title\": \"string (optional)\",\n"
                "  \"event_time\": \"string (optional)\"\n"
                "}\n"
                "Only one action per response. If all tasks are completed, return action_type 'done'. "
                "Watch for conflicts: prioritize emergency tasks over casual ones."
            )
        }
    ]
    
    for _ in range(max_steps):
        obs = env.state()
        if obs.done:
            break
            
        messages.append({
            "role": "user",
            "content": f"Current State: {obs.model_dump_json()}"
        })
        
        try:
            # Use JSON mode for structural compliance
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
                response_format={"type": "json_object"}
            )
            
            action_data = json.loads(response.choices[0].message.content)
            action = Action(**action_data)
        except Exception as e:
            print("[Baseline Error] Model generation failed:", e)
            action = Action(action_type="done")
            
        # Append assistant response to history
        messages.append({
            "role": "assistant",
            "content": action.model_dump_json(exclude_none=True)
        })
        
        # Take step in environment
        _, _, done = env.step(action)
        if done:
            break

if __name__ == "__main__":
    # Test the baseline directly from CLI
    from tasks.hard import get_task as hard_task
    from graders.hard_grader import grade as grade_hard
    
    print("Running baseline on HARD task...")
    env = OpenEnv()
    initial = hard_task()
    env.reset(initial)
    run_agent(env)
    
    final = env.state()
    reward = grade_hard(initial, final, env.history)
    print("Final Score:", reward.score)
    print("Feedback:", reward.feedback)
