
import pytest

from ai_learning_pathway.services.occupation_service import (
    get_occupation_by_code,
    get_tasks_by_code,
    get_dwas_by_code,
    get_essential_skills_by_code,
    get_transferable_skills_by_code,
    get_software_skills_by_code,
)


OCCUPATION_CODE = "15-1252.00"


def test_get_occupation_by_code():
    occupation = get_occupation_by_code(OCCUPATION_CODE)

    assert not occupation.empty
    assert (occupation["O*NET-SOC Code"] == OCCUPATION_CODE).all()


def test_get_tasks_by_code():
    tasks = get_tasks_by_code(OCCUPATION_CODE)

    assert not tasks.empty
    assert (tasks["O*NET-SOC Code"] == OCCUPATION_CODE).all()


def test_get_dwas_by_code():
    dwas = get_dwas_by_code(OCCUPATION_CODE)

    assert not dwas.empty
    assert (dwas["O*NET-SOC Code"] == OCCUPATION_CODE).all()


def test_get_essential_skills_by_code():
    essential_skills = get_essential_skills_by_code(OCCUPATION_CODE)

    assert not essential_skills.empty
    assert (
        essential_skills["O*NET-SOC Code"] == OCCUPATION_CODE
    ).all()


def test_get_transferable_skills_by_code():
    transferable_skills = get_transferable_skills_by_code(OCCUPATION_CODE)

    assert not transferable_skills.empty
    assert (
        transferable_skills["O*NET-SOC Code"] == OCCUPATION_CODE
    ).all()


def test_get_software_skills_by_code():
    software_skills = get_software_skills_by_code(OCCUPATION_CODE)

    assert not software_skills.empty
    assert (
        software_skills["O*NET-SOC Code"] == OCCUPATION_CODE
    ).all()


def test_get_occupation_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No occupation found with code: INVALID"
    ):
        get_occupation_by_code("INVALID")


def test_get_tasks_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No tasks found for occupation code: INVALID"
    ):
        get_tasks_by_code("INVALID")


def test_get_dwas_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No DWAs found for occupation code: INVALID"
    ):
        get_dwas_by_code("INVALID")


def test_get_essential_skills_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No essential skills found for occupation code: INVALID"
    ):
        get_essential_skills_by_code("INVALID")


def test_get_transferable_skills_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No transferable skills found for occupation code: INVALID"
    ):
        get_transferable_skills_by_code("INVALID")


def test_get_software_skills_by_code_invalid_code():
    with pytest.raises(
        ValueError,
        match="No software skills found for occupation code: INVALID"
    ):
        get_software_skills_by_code("INVALID")
