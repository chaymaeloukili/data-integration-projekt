# Tests for the rules of the combined dataset (scripts/combined_dataset.py)
# Run from the main folder: python -m pytest
#
# Idea: the real data must pass all rules, and broken copies of the data must be stopped.
# Each test breaks the data in one way and checks that check_combined() raises an AssertionError.

import sys
from pathlib import Path

import pandas as pd
import pytest

# make the scripts folder importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import combined_dataset as cd


@pytest.fixture
def combined():
    # build the combined dataset from the cleaned files, like the pipeline does
    q3, q6, price, ctx, q9 = cd.load()
    df, _ = cd.combine(q3, q6, price, ctx, q9)
    return df


def test_real_data_passes(combined):
    # the real data must pass all rules without an error
    cd.check_combined(combined)


def test_year_twice_is_stopped(combined):
    broken = pd.concat([combined, combined.tail(1)])
    with pytest.raises(AssertionError):
        cd.check_combined(broken)


def test_missing_year_is_stopped(combined):
    broken = combined[combined["year"] != 2010]
    with pytest.raises(AssertionError):
        cd.check_combined(broken)


def test_missing_population_is_stopped(combined):
    broken = combined.copy()
    broken.loc[0, "population"] = None
    with pytest.raises(AssertionError):
        cd.check_combined(broken)


def test_tickets_per_person_out_of_range_is_stopped(combined):
    broken = combined.copy()
    broken.loc[0, "tickets_per_capita"] = 5.0  # more than 3 visits per person is not realistic
    with pytest.raises(AssertionError):
        cd.check_combined(broken)


def test_negative_top_films_is_stopped(combined):
    broken = combined.copy()
    broken.loc[0, "top_films_released"] = -1
    with pytest.raises(AssertionError):
        cd.check_combined(broken)


def test_titles_without_top_film_are_stopped(combined):
    broken = combined.copy()
    no_film = broken.index[broken["top_films_released"] == 0][0]
    broken.loc[no_film, "top_films_titles"] = "Some film"
    with pytest.raises(AssertionError):
        cd.check_combined(broken)