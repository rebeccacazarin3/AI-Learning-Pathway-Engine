
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.user_skill import UserSkill
from ai_learning_pathway.models.proficiency import ProficiencyLevel


def test_user_profiles_maintain_independent_skill_collections():
    profile1 = UserProfile()
    profile2 = UserProfile()

    python_skill = UserSkill(
        skill_id="SKL-001",
        proficiency=ProficiencyLevel.INTERMEDIATE,
        source="user"
    )

    profile1.skills.append(python_skill)

    assert len(profile1.skills) == 1
    assert len(profile2.skills) == 0
