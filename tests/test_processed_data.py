from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "Data" / "Processed"


def load_processed(filename: str) -> pd.DataFrame:
    path = PROCESSED_DIR / filename
    assert path.exists(), f"Missing processed output: {path}"
    return pd.read_csv(path)


def test_country_year_dataset_has_expected_grain_and_coverage():
    df = load_processed("Breast_Cancer_Country_Year_Analysis.csv")

    assert len(df) == 6_256
    assert df["iso3"].nunique() == 184
    assert df["year"].nunique() == 34
    assert df["year"].min() == 1990
    assert df["year"].max() == 2023
    assert not df.duplicated(["iso3", "year"]).any()
    assert (df.groupby("iso3")["year"].nunique() == 34).all()


def test_analytical_measures_are_present_and_valid():
    df = load_processed("Breast_Cancer_Country_Year_Analysis.csv")
    rate_columns = ["death_rate", "incidence_rate", "dalys_rate"]

    for column in rate_columns:
        assert column in df.columns
        values = pd.to_numeric(df[column], errors="coerce")
        assert values.notna().all(), f"Unexpected missing values in {column}"
        assert np.isfinite(values).all(), f"Non-finite values in {column}"
        assert (values >= 0).all(), f"Negative values in {column}"


def test_survival_estimates_and_uncertainty_bounds_are_consistent():
    df = load_processed("Breast_Cancer_Country_Year_Analysis.csv")
    country_level = df.drop_duplicates("iso3")

    required = [
        "survival_5y_pct",
        "survival_lower_pct",
        "survival_upper_pct",
    ]
    assert set(required).issubset(country_level.columns)

    for column in required:
        values = pd.to_numeric(country_level[column], errors="coerce")
        assert values.notna().all()
        assert values.between(0, 100).all()

    assert (
        country_level["survival_lower_pct"]
        <= country_level["survival_5y_pct"]
    ).all()
    assert (
        country_level["survival_5y_pct"]
        <= country_level["survival_upper_pct"]
    ).all()


def test_country_summary_is_one_row_per_country():
    df = load_processed("Breast_Cancer_Country_Summary.csv")

    assert len(df) == 184
    assert df["iso3"].nunique() == 184
    assert not df["iso3"].duplicated().any()

    expected_metrics = {
        "death_rate_change_pct",
        "incidence_rate_change_pct",
        "dalys_rate_change_pct",
        "survival_gap_vs_income_median_pp",
    }
    assert expected_metrics.issubset(df.columns)

    for column in expected_metrics:
        values = pd.to_numeric(df[column], errors="coerce")
        assert values.notna().all()
        assert np.isfinite(values).all()


def test_integrated_dataset_has_expected_scope():
    df = load_processed("Breast_Cancer_Integrated_Dataset.csv")

    assert len(df) == 56_304
    assert df["iso3"].nunique() == 184
    assert df["iso3"].notna().all()

    expected = {
        "measure_name",
        "age_name",
        "metric_name",
        "year",
        "val",
        "survival_5y_pct",
        "gdp_per_capita_ppp",
        "income_group",
    }
    assert expected.issubset(df.columns)


def test_country_mapping_is_auditable_and_one_to_one():
    df = load_processed("GBD_ISO3_Country_Mapping.csv")

    assert len(df) == 204
    assert df["gbd_country"].notna().all()
    assert df["gbd_country"].is_unique

    mapped = df[df["iso3"].notna()]
    assert len(mapped) == 193
    assert mapped["iso3"].is_unique
    assert set(mapped["mapping_status"].dropna()).issubset(
        {"Exact/Normalized", "Alias", "Verified alias"}
    )
    assert (df["mapping_status"] == "Unmatched").sum() == 11
