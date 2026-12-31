
from ai_learning_pathway.services.skill_submission_service import handle_skill_submission
from ai_learning_pathway.models.user_profile_model import UserProfile
from ai_learning_pathway.models.proficiency import ProficiencyLevel
from ai_learning_pathway.models.skill_submission_status import SkillSubmissionStatus
from ai_learning_pathway.models.user_skill import UserSkill
import pytest
from ai_learning_pathway.models.skill_check_result import SkillCheckResult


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

def test_handle_skill_submission_new_skill(monkeypatch):
# Mock the find_skill_by_name function to return a mock Python skill containing skill_id and name
    mock_skill = {"skill_id": "SKL-0001", "name": "Python"}
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.find_skill_by_name", lambda skill_name: mock_skill)
    profile_empty = UserProfile()
    result = handle_skill_submission(submitted_skill= "Python", proficiency=ProficiencyLevel.BEGINNER, source="test", profile=profile_empty)

    assert result["status"] == SkillSubmissionStatus.CONFIRMATION_REQUIRED
    assert result["skill"] == mock_skill
    assert result["user_skill"] == UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.BEGINNER, source="test")
    assert result["review"] is None
    assert result["message"] == "New skill identified: Python. Would you like to add it to your profile?"
    assert profile_empty.skills == []  # Ensure the profile's skills list is still empty since the skill is new and not yet added

def test_handle_skill_submission_duplicate_skill(monkeypatch):
    # Mock the find_skill_by_name function to return a mock Python skill containing skill_id and name
    mock_skill = {"skill_id": "SKL-0001", "name": "Python"}
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.find_skill_by_name", lambda skill_name: mock_skill)
    
    # Create a profile with an existing Python skill
    existing_user_skill = UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.BEGINNER, source="test")
    profile_with_python = UserProfile(skills=[existing_user_skill])
    result = handle_skill_submission(submitted_skill= "Python", proficiency=ProficiencyLevel.BEGINNER, source="test", profile=profile_with_python)

    assert result["status"] == SkillSubmissionStatus.DUPLICATE
    assert result["skill"] == existing_user_skill
    assert result["user_skill"] == existing_user_skill
    assert result["review"] is None
    assert result["message"] == "You already have Python in your profile with a proficiency level of Beginner. Would you like to update your proficiency level?"

def test_handle_skill_submission_conflict(monkeypatch):
    # Mock the find_skill_by_name function to return a mock Python skill containing skill_id and name
    mock_skill = {"skill_id": "SKL-0001", "name": "Python"}
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.find_skill_by_name", lambda skill_name: mock_skill)
    
    # Create a profile with an existing Python skill at BEGINNER level
    existing_user_skill = UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.BEGINNER, source="test")
    profile_with_python = UserProfile(skills=[existing_user_skill])
    
    # Submit the same skill but with a different proficiency level (INTERMEDIATE)
    result = handle_skill_submission(submitted_skill= "Python", proficiency=ProficiencyLevel.INTERMEDIATE, source="test", profile=profile_with_python)

    assert result["status"] == SkillSubmissionStatus.REVIEW_REQUIRED
    assert result["skill"] == existing_user_skill
    assert result["user_skill"] == UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.INTERMEDIATE, source="test")
    assert result["review"] is not None
    assert result["review"].existing_skill == existing_user_skill
    assert result["review"].proposed_skill == UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.INTERMEDIATE, source="test")
    assert result["message"] == "You already have Python recorded as Beginner, but your new submission indicates Intermediate. Please review this discrepancy before updating your profile."
    assert profile_with_python.skills[0].proficiency == ProficiencyLevel.BEGINNER
    
def test_handle_skill_submission_unexpected_status(monkeypatch):
    # 1. Create your mock objects
    mock_skill = {"skill_id": "SKL-0001", "name": "Python"}
    mock_user_skill = UserSkill(skill_id="SKL-0001", proficiency=ProficiencyLevel.BEGINNER, source="test")
    unexpected_result = SkillCheckResult(
        status="Unexpected",
        proposed_skill=mock_user_skill
    )
    # 2. Apply monkeypatch
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.find_skill_by_name", lambda skill_name: mock_skill)
    monkeypatch.setattr("ai_learning_pathway.services.skill_submission_service.classify_skill_submission", lambda profile, proposed_skill: unexpected_result)
    #3. Create your profile
    profile_empty = UserProfile()
    # 4. Verify the exception
    with pytest.raises(RuntimeError):
        handle_skill_submission(
            submitted_skill="Python",
            proficiency=ProficiencyLevel.BEGINNER,
            source="test",
            profile=profile_empty
        )
