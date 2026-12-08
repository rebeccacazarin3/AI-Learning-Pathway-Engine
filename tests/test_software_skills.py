
from ai_learning_pathway.services.occupation_service import get_software_skills_by_code


def test_software_skills_by_code():
    software_skills = get_software_skills_by_code("15-1252.00")

    assert not software_skills.empty, "Software skills DataFrame is empty"

    assert (
        software_skills["O*NET-SOC Code"] == "15-1252.00"
    ).all(), "O*NET-SOC Code column does not match the expected value"

    assert "Element Name" in software_skills.columns
    assert "Hot Technology" in software_skills.columns
    assert "In Demand" in software_skills.columns
