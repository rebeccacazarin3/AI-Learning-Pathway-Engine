from ai_learning_pathway.services.skill_registry_service import find_skill_by_name

def handle_skill_submission(submitted_skill: str) -> dict:
    # Look up the submitted skill
    skill = find_skill_by_name(submitted_skill)
    # Check the result of the lookup and return an appropriate response 
    if skill is None:
        return {
            "status": "NOT_FOUND",
            "skill": None, 
            "message": f"We could not find {submitted_skill} in the catalog. Please check the spelling of {submitted_skill}."
        }

    else:
        return {
            "status": "FOUND",
            "skill": skill,
            "message": None
        }