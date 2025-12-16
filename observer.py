from ollama import chat
from memory import save_entry, load_recent
from prompts import SYSTEM_PROMPT

recent_observations = []

while True:
    obs = input("\nUrban observation (or 'q'): ")
    if obs == 'q':
        break
        
    recent_observations.append(obs)
    
    if len(recent_observations) > 3:
        recent_observations.pop(0)

    recent_entries = load_recent(5)
    past_context = "\n".join(
       f"- {e['observation']}" for e in recent_entries
    )

    context = "\n".join(recent_observations)

    content = f"""
                Recent History:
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
    
    analysis = response["message"]["content"]
    print("\nAnalysis:\n", analysis)
    save_entry({"observation": content, "analysis": analysis})