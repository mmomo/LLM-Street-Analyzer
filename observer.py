from ollama import chat
from memory import save_entry, load_recent
from prompts import SYSTEM_PROMPT
from tools import save_observations

# recent_observations = []
recent_entries = load_recent(3)

past_context = "\n".join(
    f"- {e['observation']}" for e in recent_entries
)

while True:
    obs = input("\nUrban observation (or 'q'): ")
    if obs.lower() == 'q':
        break
        
    # recent_observations.append(obs)
    #
    # if len(recent_observations) > 3:
    #     recent_observations.pop(0)

    # context = "\n".join(recent_observations)

    content = f"""
                Recent observations:
                {past_context}
                New observations:
                {obs}
                """

    response = chat(
        model="mistral",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": content}
        ]
    )
    
    chatResponse = response["message"]["content"]
    print("\nAnalysis:\n", chatResponse)

    if "DECISION:" in chatResponse:
        print("Decision exists")

        decision = chatResponse.split("DECISION:")[1].strip()

        print("Decision:", decision)

        if decision == "SAVE_OBSERVATION":
            result = save_observations(obs, chatResponse)
            print("\n[Tool executed]:", result)
        else:
            print("\n[No action taken]")