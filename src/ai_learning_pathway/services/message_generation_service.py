
def generate_new_skill_message(skill_name: str) -> str:
    
    if not isinstance(skill_name, str) or not skill_name.strip():
        raise ValueError("Skill name must be a non-empty string.")

    message = f"New skill identified: {skill_name}. Would you like to add it to your profile?"

    return message