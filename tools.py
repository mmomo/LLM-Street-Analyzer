from memory import save_entry

def save_observations(observation, analysis):
    """
    Save an urban observation and its analysis
    """
    save_entry({
        'observation': observation,
        'analysis': analysis
    })

    return "Observation saved"