from ai_learning_pathway.models.user_skill import UserSkill
from ai_learning_pathway.models.skill_check_result import SkillCheckResult
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.skill_check_status import SkillCheckStatus
from ai_learning_pathway.models.skill_review import SkillReview
from ai_learning_pathway.models.review_status import ReviewStatus
from ai_learning_pathway.models.proficiency import ProficiencyLevel

def classify_skill_submission(profile : UserProfile, proposed_skill : UserSkill) -> SkillCheckResult:
    for existing_skill in profile.skills:
        if existing_skill.skill_id == proposed_skill.skill_id:
            if existing_skill.proficiency == proposed_skill.proficiency:
                return SkillCheckResult(
                    status=SkillCheckStatus.DUPLICATE,
                    proposed_skill=proposed_skill,
                    existing_skill=existing_skill
                )
            else:
                return SkillCheckResult(
                    status=SkillCheckStatus.CONFLICT,
                    proposed_skill=proposed_skill,
                    existing_skill=existing_skill
                )
    return SkillCheckResult(
        status=SkillCheckStatus.NEW,
        proposed_skill=proposed_skill
    )

def create_skill_review(
        skill_check_result: SkillCheckResult,
        category: str,
        reason: str
    ) -> SkillReview:

    if skill_check_result.status != SkillCheckStatus.CONFLICT:
        raise ValueError("A skill review can only be created for a conflict.")

    review = SkillReview(
        existing_skill=skill_check_result.existing_skill,
        proposed_skill=skill_check_result.proposed_skill,
        category=category,
        reason=reason
    )

    return review

def add_new_skill(
        profile: UserProfile,
        skill_check_result: SkillCheckResult
    ) -> UserProfile:
    
    if skill_check_result.status == SkillCheckStatus.NEW:
        profile.skills.append(skill_check_result.proposed_skill)
    else:
        raise ValueError("Only new skills can be added.")
    return profile


def generate_conflict_message(skill_check_result: SkillCheckResult, skill_name: str) -> str:
    #Verify that the status is CONFLICT, if not raise an error
    if skill_check_result.status != SkillCheckStatus.CONFLICT:
        raise ValueError("A conflict message can only be created for a conflict.")

    if not isinstance(skill_name, str) or not skill_name.strip():
        raise ValueError("Skill name must be a non-empty string.")

    existing_proficiency = skill_check_result.existing_skill.proficiency.value
    proposed_proficiency = skill_check_result.proposed_skill.proficiency.value

    #Generate a message that states the conflict that includes the skill name, existing proficiency, and proposed proficiency.
    message = (
        f"You already have {skill_name} recorded as {existing_proficiency}, "
        f"but your new submission indicates {proposed_proficiency}. "
        "Please review this discrepancy before updating your profile."
    )

    return message

def resolve_skill_review(profile, skill_review, decision):

    if skill_review.review_status != ReviewStatus.PENDING:
        raise ValueError("Only pending reviews can be resolved.")

    if decision not in (ReviewStatus.ACCEPTED, ReviewStatus.DECLINED):
        raise ValueError("Decision must be ACCEPTED or DECLINED.")

    if decision == ReviewStatus.ACCEPTED:
        # Update the existing skill's proficiency here
        skill_review.existing_skill.proficiency = skill_review.proposed_skill.proficiency

    # Update the review status here
    skill_review.review_status = decision

    return profile

def generate_user_skill(canonical_skill: dict, proficiency: ProficiencyLevel, source: str) -> UserSkill:
    if not isinstance(proficiency, ProficiencyLevel):
        raise ValueError("Proficiency must be an instance of ProficiencyLevel.")

    if not isinstance(source, str) or not source.strip():
        raise ValueError("Source must be a string.")

    if not isinstance(canonical_skill, dict):
        raise TypeError("Canonical skill must be a dictionary.")

    if "skill_id" not in canonical_skill:
        raise KeyError("Canonical skill dictionary must contain 'skill_id'.")

    if not isinstance(canonical_skill["skill_id"], str):
        raise TypeError("Skill ID must be a string.")

    if not canonical_skill["skill_id"].strip():
        raise ValueError("Skill ID must be a non-empty string.")

    result = UserSkill(
        skill_id=canonical_skill["skill_id"],
        proficiency=proficiency,
        source=source
    )

    return result