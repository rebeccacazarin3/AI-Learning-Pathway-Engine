import pandas as pd
import pytest

from ai_learning_pathway.data.transformations import (
    transform_transferable_skills,
    transform_dwas,
    transform_software_skills,
    transform_essential_skills,
)

from ai_learning_pathway.services import occupation_profile


def test_transferable_skills_transformation():
    # Retrieve and transform the data
    raw_skills = occupation_profile.get_transferable_skills_by_code("15-1252.00")
    result = transform_transferable_skills(raw_skills)

    # Verify the transformed DataFrame
    assert not result.empty, "Expected a non-empty transformed DataFrame"
    assert len(result) == 25, "Expected 25 transferable skills"

    assert list(result.columns) == [
        "Rank", "Element Name", "Importance", "Level"
    ], "Expected columns in the transformed DataFrame"

    assert result.iloc[0]["Element Name"] == "Programming", (
        "The first skill should be Programming."
    )

    # Verify ValueError for an empty DataFrame
    with pytest.raises(
        ValueError,
        match="The transferable skills DataFrame is empty."
    ):
        transform_transferable_skills(pd.DataFrame())


def test_dwas_transformation():
    # Retrieve and transform the data
    raw_dwas = occupation_profile.get_dwas_by_code("15-1252.00")
    result = transform_dwas(raw_dwas)

    # Verify the transformed data
    assert len(result) == 18
    assert len(result) == len(set(result))

    # Verify ValueError for an empty DataFrame
    with pytest.raises(
        ValueError,
        match="The DWA DataFrame is empty."
    ):
        transform_dwas(pd.DataFrame())


def test_software_skills_transformation():
    # Retrieve and transform the data
    raw_software_skills = occupation_profile.get_software_skills_by_code(
        "15-1252.00"
    )
    result = transform_software_skills(raw_software_skills)

    # Verify the transformed DataFrame
    assert not result.empty, "Expected a non-empty transformed DataFrame"

    assert list(result.columns) == [
        "Element Name", "Workplace Examples"
    ], "Expected columns in the transformed DataFrame"

    assert len(set(result["Element Name"])) == len(result), (
        "Expected unique Element Names in the transformed DataFrame"
    )

    # Verify the structure and values of workplace examples
    assert set(result.iloc[0]["Workplace Examples"][0].keys()) == {
        "Workplace Example",
        "Hot Technology",
        "In Demand"
    }, "Expected each workplace example to contain all three fields"

    assert result.iloc[0]["Workplace Examples"][0]["Hot Technology"] in [
        "Y", "N"
    ], "Expected Hot Technology to be either Y or N"

    for index, row in result.iterrows():
        assert isinstance(row["Workplace Examples"], list), (
            "Expected Workplace Examples to be a list"
        )

        for example in row["Workplace Examples"]:
            assert example["Hot Technology"] in ["Y", "N"], (
                "Expected Hot Technology to be either Y or N"
            )

            assert example["In Demand"] in ["Y", "N"], (
                "Expected In Demand to be either Y or N"
            )

            assert set(example.keys()) == {
                "Workplace Example",
                "Hot Technology",
                "In Demand"
            }, "Expected each workplace example to contain all three fields"

    # Verify ValueError for an empty DataFrame
    with pytest.raises(
        ValueError,
        match="The software skills DataFrame is empty."
    ):
        transform_software_skills(pd.DataFrame())


def test_essential_skills_transformation():
    # Retrieve and transform the data
    raw_essential_skills = occupation_profile.get_essential_skills_by_code(
        "15-1252.00"
    )
    result = transform_essential_skills(raw_essential_skills)

    # Verify the DataFrame is not empty
    assert not result.empty, "Expected a non-empty transformed DataFrame"

    # Verify the expected columns
    assert list(result.columns) == [
        "Rank", "Element Name", "Importance", "Level"
    ], "Expected columns in the transformed DataFrame"

    # Verify descending Importance order
    assert result["Importance"].is_monotonic_decreasing, (
        "Expected Importance values to be in decreasing order"
    )

    # Verify ValueError for an empty DataFrame
    with pytest.raises(
        ValueError,
        match="The essential skills DataFrame is empty."
    ):
        transform_essential_skills(pd.DataFrame())