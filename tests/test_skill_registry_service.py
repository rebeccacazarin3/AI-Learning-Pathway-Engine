from ai_learning_pathway.services.skill_registry_service import find_skill_by_name

def test_find_skill_by_name_exact_match ():
    # create an exact skill - Python
    exact_skill  = find_skill_by_name("Python")

    assert exact_skill is not None
    assert exact_skill["name"] == "Python"
    assert exact_skill["skill_id"] == "SKL-0001"

def test_find_skill_by_name_case_insensitive():
    #create a case-insensitive lookup
    insen_lookup = find_skill_by_name("sQl")

    assert insen_lookup is not None
    assert insen_lookup["name"] == "SQL"
    assert insen_lookup["skill_id"] == "SKL-0002"

def test_find_skill_by_name_not_found ():
#create a not found skill
    not_found = find_skill_by_name("Java")

    assert not_found is None
