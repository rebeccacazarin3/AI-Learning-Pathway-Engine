from ai_learning_pathway.data.loader import load_skill_catalog

def find_skill_by_name(submitted_skill: str) -> dict | None:
    skills = load_skill_catalog()
    
    for skill in skills:
        if skill["name"].casefold() == submitted_skill.casefold():
            return skill

    return None


    