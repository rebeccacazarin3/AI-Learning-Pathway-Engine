
from ai_learning_pathway.services.skill_registry_service import find_skill_by_name


def test_find_skill_by_name_exact_match():
    # Test an exact skill-name match.
    exact_skill = find_skill_by_name("Python")

    assert exact_skill is not None
    assert exact_skill["name"] == "Python"
    assert exact_skill["skill_id"] == "SKL-0001"


def test_find_skill_by_name_case_insensitive():
    # Test a case-insensitive skill-name lookup.
    insensitive_lookup = find_skill_by_name("sQl")

    assert insensitive_lookup is not None
    assert insensitive_lookup["name"] == "SQL"
    assert insensitive_lookup["skill_id"] == "SKL-0002"


def test_find_skill_by_name_not_found():
    # Test a skill that does not exist in the catalog.
    not_found = find_skill_by_name("Java")

    assert not_found is None
