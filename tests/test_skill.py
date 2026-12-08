
from ai_learning_pathway.models.user_skill import UserSkill
from ai_learning_pathway.models.proficiency import ProficiencyLevel


def test_user_skill_initialization():
    skill = UserSkill(
        skill_id="SKL-001",
        proficiency=ProficiencyLevel.INTERMEDIATE,
        source="user"
    )

    assert skill.skill_id == "SKL-001"
    assert skill.proficiency == ProficiencyLevel.INTERMEDIATE
    assert skill.proficiency.value == "Intermediate"
    assert skill.source == "user"
