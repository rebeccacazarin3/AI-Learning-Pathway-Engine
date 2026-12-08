
import pandas as pd

from ai_learning_pathway.data.loader import (
    load_occupations,
    load_task_statements,
    load_essential_skills,
)


def test_load_occupations():
    result = load_occupations()

    assert isinstance(result, pd.DataFrame), (
        "Expected occupations to be a DataFrame."
    )
    assert not result.empty, "Expected occupation data to be non-empty."


def test_load_task_statements():
    result = load_task_statements()

    assert isinstance(result, pd.DataFrame), (
        "Expected task statements to be a DataFrame."
    )
    assert not result.empty, "Expected task statements to be non-empty."


def test_load_essential_skills():
    result = load_essential_skills()

    assert isinstance(result, pd.DataFrame), (
        "Expected essential skills to be a DataFrame."
    )
    assert not result.empty, "Expected essential skills to be non-empty."
