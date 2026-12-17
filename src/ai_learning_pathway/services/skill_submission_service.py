
from ai_learning_pathway.services.skill_registry_service import find_skill_by_name
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.proficiency import ProficiencyLevel
from ai_learning_pathway.services.user_profile import generate_user_skill, classify_skill_submission
from ai_learning_pathway.models.skill_submission_status import SkillSubmissionStatus

# This will be the orchestration layer
def handle_skill_submission(submitted_skill: str, proficiency: ProficiencyLevel, source: str, profile: UserProfile) -> dict:
    skill = find_skill_by_name(submitted_skill)
    user_skill = generate_user_skill(skill["skill_id"], proficiency, source)
    skill_check_result = classify_skill_submission(profile, user_skill)

    # Check the result of the lookup and return an appropriate response 
    if skill is None:
        return {
            "status": SkillSubmissionStatus.NOT_FOUND,
            "skill": None, 
            "message": f"We could not find {submitted_skill} in the catalog. Please check the spelling of {submitted_skill}."
        }

    return {
        "status": "FOUND",
        "skill": skill,
        "message": None
        }
