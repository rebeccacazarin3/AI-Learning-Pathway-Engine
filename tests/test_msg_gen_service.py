
from ai_learning_pathway.services.message_generation_service import generate_new_skill_message
import pytest

def test_generate_new_skill_message():
    skill_name = "Python"
    expected_message = f"New skill identified: {skill_name}. Would you like to add it to your profile?"
    assert generate_new_skill_message(skill_name) == expected_message

def test_generate_new_skill_message_rejects_empty_string():
    with pytest.raises(ValueError):
        generate_new_skill_message("")  # Test with empty string

def test_generate_new_skill_message_rejects_whitespace_string():
    with pytest.raises(ValueError):
        generate_new_skill_message("   ")  # Test with whitespace string

def test_generate_new_skill_message_rejects_non_string():
    with pytest.raises(ValueError):
        generate_new_skill_message(123)  # Test with non-string input