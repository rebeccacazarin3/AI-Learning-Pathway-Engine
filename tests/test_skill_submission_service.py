
from ai_learning_pathway.services.skill_submission_service import handle_skill_submission
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.proficiency import ProficiencyLevel
from ai_learning_pathway.models.skill_submission_status import SkillSubmissionStatus


def test_handle_skill_submission_not_found(monkeypatch):
    # Mock the find_skill_by_name function to return None
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.find_skill_by_name", lambda skill_name: None)
    profile_empty = UserProfile()
    result = handle_skill_submission(submitted_skill= "Knitting", proficiency=ProficiencyLevel.BEGINNER, source="test", profile=profile_empty)
    
    assert result["status"] == SkillSubmissionStatus.NOT_FOUND
    assert result["skill"] is None
    assert result["user_skill"] is None
    assert result["review"] is None
    assert result["message"] == "We could not find Knitting in the catalog. Please check the spelling of Knitting."

