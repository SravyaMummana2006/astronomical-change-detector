import sys
from pathlib import Path

import pandas as pd
import pytest

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from change_engine import (
    compute_brightness_change,
    compute_confidence,
    flag_significant_changes,
    generate_explanation,
)


def test_brightness_delta_and_percent_change():
    df = pd.DataFrame(
        {
            "object_id": ["star_a", "star_a", "star_b"],
            "observation_date": ["2026-01-02", "2026-01-01", "2026-01-01"],
            "brightness": [120.0, 100.0, 50.0],
        }
    )
    out = compute_brightness_change(df)
    star_a = out[out["object_id"] == "star_a"].reset_index(drop=True)
    assert pd.isna(star_a.loc[0, "brightness_change"])
    assert star_a.loc[1, "brightness_change"] == pytest.approx(20.0)
    assert star_a.loc[1, "percent_change"] == pytest.approx(20.0)


def test_confidence_scoring_and_levels():
    df = pd.DataFrame(
        {
            "object_id": ["s1", "s1", "s2", "s2", "s3", "s3"],
            "observation_date": ["2026-01-01", "2026-01-02"] * 3,
            "brightness": [100.0, 112.0, 100.0, 106.0, 100.0, 101.0],
            "noise_level": [2.0, 2.0, 2.0, 2.0, 2.0, 2.0],
        }
    )
    out = compute_brightness_change(df)
    out = flag_significant_changes(out, threshold=10)
    out = compute_confidence(out)

    second_obs = out[out["observation_date"] == "2026-01-02"].set_index("object_id")
    assert bool(second_obs.loc["s1", "significant"]) is True
    assert second_obs.loc["s1", "confidence_score"] == pytest.approx(6.0)
    assert second_obs.loc["s1", "confidence_level"] == "High"
    assert second_obs.loc["s2", "confidence_level"] == "Medium"
    assert second_obs.loc["s3", "confidence_level"] == "Low"


def test_explanation_labels():
    df = pd.DataFrame(
        {
            "object_id": ["s1", "s1", "s1", "s1"],
            "observation_date": ["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04"],
            "brightness": [100.0, 125.0, 110.0, 110.0],
        }
    )
    out = generate_explanation(compute_brightness_change(df))
    assert list(out["explanation"]) == [
        "Initial observation",
        "Sudden spike",
        "Gradual decrease",
        "No change",
    ]
