
import pandas as pd
import pytest

from ai_learning_pathway.services.occupation_profile import (
    get_occupation_profile,
)

from ai_learning_pathway.models.occupation import Occupation


def test_invalid_occupation_profile():
    with pytest.raises(ValueError):
        get_occupation_profile("INVALID")


def test_valid_occupation_profile():
    profile = get_occupation_profile("15-1252.00")

    assert isinstance(profile["occupation"], Occupation)
    assert "tasks" in profile
    assert "dwas" in profile
    assert "essential_skills" in profile
    assert "transferable_skills" in profile
    assert "software_skills" in profile


def test_dwas_count_and_uniqueness():
    profile = get_occupation_profile("15-1252.00")

    assert len(profile["dwas"]) == 18
    assert len(profile["dwas"]) == len(set(profile["dwas"]))


def test_essential_skills():
    profile = get_occupation_profile("15-1252.00")

    assert "essential_skills" in profile
    assert isinstance(profile["essential_skills"], pd.DataFrame)
    assert not profile["essential_skills"].empty


def test_transferable_skills():
    profile = get_occupation_profile("15-1252.00")

    assert "transferable_skills" in profile
    assert isinstance(profile["transferable_skills"], pd.DataFrame)
    assert not profile["transferable_skills"].empty


def test_software_skills():
    profile = get_occupation_profile("15-1252.00")

    assert "software_skills" in profile
    assert isinstance(profile["software_skills"], pd.DataFrame)
    assert not profile["software_skills"].empty
    assert len(profile["software_skills"]) == 67

    assert set(profile["software_skills"].columns) == {
        "Element Name", "Workplace Examples"
    }

    total_examples = sum(
        len(examples)
        for examples in profile["software_skills"]["Workplace Examples"]
    )
    assert total_examples == 430

    for _, row in profile["software_skills"].iterrows():
        assert isinstance(row["Workplace Examples"], list)

        for example in row["Workplace Examples"]:
            assert isinstance(example, dict)

            assert example["Hot Technology"] in ["Y", "N"]
            assert example["In Demand"] in ["Y", "N"]

            assert set(example.keys()) == {
                "Workplace Example",
                "Hot Technology",
                "In Demand"
            }, "Expected each workplace example to contain all three fields"
