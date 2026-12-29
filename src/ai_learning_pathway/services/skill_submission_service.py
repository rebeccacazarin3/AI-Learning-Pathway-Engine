
from ai_learning_pathway.services.skill_registry_service import find_skill_by_name
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.proficiency import ProficiencyLevel
from ai_learning_pathway.services.user_profile import generate_user_skill, classify_skill_submission, create_skill_review,generate_conflict_message
from ai_learning_pathway.models.skill_submission_status import SkillSubmissionStatus
from ai_learning_pathway.services.message_generation_service import generate_new_skill_message
from ai_learning_pathway.models.skill_check_status import SkillCheckStatus


# This will be the orchestration layer
def handle_skill_submission(submitted_skill: str, proficiency: ProficiencyLevel, source: str, profile: UserProfile) -> dict:
    skill = find_skill_by_name(submitted_skill)
    if skill is None:
        return {
            "status": SkillSubmissionStatus.NOT_FOUND,
            "skill": None, 
            "user_skill": None,
            "review": None,
            "message": f"We could not find {submitted_skill} in the catalog. Please check the spelling of {submitted_skill}."
        }
    
    user_skill = generate_user_skill(skill["skill_id"], proficiency, source)
    skill_check_result = classify_skill_submission(profile, user_skill)

    if skill_check_result.status == SkillCheckStatus.NEW:
        message = generate_new_skill_message(skill["name"])
        return {
            "status": SkillSubmissionStatus.CONFIRMATION_REQUIRED,
            "skill": skill,
            "user_skill": user_skill,
            "review": None,
            "message": message
        }

    elif skill_check_result.status == SkillCheckStatus.DUPLICATE:
        return {
            "status": SkillSubmissionStatus.DUPLICATE,
            "skill": skill_check_result.existing_skill,
            "user_skill": skill_check_result.existing_skill,
            "review": None,
            "message": f"You already have {skill['name']} in your profile with a proficiency level of {skill_check_result.existing_skill.proficiency.value}."
            f" Would you like to update your proficiency level?"
        }

    elif skill_check_result.status == SkillCheckStatus.CONFLICT:
        skill_review = create_skill_review(
            skill_check_result,
            category="Proficiency Conflict",
            reason="User submitted a different proficiency level for an existing skill."
        )
        message = generate_conflict_message(skill_check_result, skill["name"])
        return {
            "status": SkillSubmissionStatus.REVIEW_REQUIRED,
            "skill": skill_check_result.existing_skill,
            "user_skill": skill_check_result.proposed_skill,
            "review": skill_review,
            "message":  message
        }

    raise RuntimeError(f"Unexpected skill classification status: {skill_check_result.status}")