# Data Dictionary

This dictionary describes the principal source, processed, and analytical files in this repository. Exact source-column names are retained where they originate from IHME/WHO; processed files use standardized names where applicable.

## Repository data layers

| Layer | Folder | Purpose |
|---|---|---|
| Raw | `Data/Raw/` | Original extracts used by the workflow. The World Bank file is refreshed by notebook 03. |
| Processed | `Data/Processed/` | Validated, standardized, mapped, integrated, and analysis-ready outputs. |

## Raw files

### `GBD_Breast_Cancer_Raw.csv`

IHME GBD breast cancer estimates. Important fields:

| Field | Meaning |
|---|---|
| `location_id`, `location_name` | GBD geographic identifier and location label. |
| `year` | Estimate year (1990–2023). |
| `measure_name` | Epidemiological measure: Incidence, Deaths, or DALYs. |
| `age_name` | Age category; the analysis selects Age-standardized. |
| `metric_name` | Number or Rate; the analysis selects Rate. |
| `val` | Point estimate. |
| `lower`, `upper` | Lower and upper uncertainty bounds. |

### `WHO_Breast_Cancer_Survival_Raw.csv`

WHO five-year net survival estimates for the 2017–2021 diagnosis period. Key source fields include `SpatialDimValueCode` (ISO3), `Location` (country), `ParentLocationCode` / `ParentLocation` (WHO region), `Period`, `Indicator`, `FactValueNumeric` (point estimate), `FactValueNumericLow` and `FactValueNumericHigh` (uncertainty bounds), and `DateModified`.

### `WorldBank_Economic_Context_Raw.csv`

World Bank GDP and country metadata collected by notebook 03.

| Field | Meaning |
|---|---|
| `iso3` | ISO3 country code. |
| `country` | Country label from the GDP indicator response. |
| `gdp_per_capita_ppp` | Arithmetic mean of available annual GDP per capita PPP observations for 2017–2021, in constant 2021 international dollars. |
| `country_wb` | Country label from World Bank country metadata. |
| `region` | World Bank geographic region. |
| `income_group` | World Bank income classification returned at collection time. |

## Processed files

| File | Grain | Description |
|---|---|---|
| `GBD_Breast_Cancer_Clean.csv` | Source record | Sorted working copy of GBD source data. No rows are intentionally removed in notebook 01. |
| `WHO_Breast_Cancer_Survival_Clean.csv` | Country | Standardized survival estimate, uncertainty bounds, ISO3, WHO region, period, and indicator. |
| `WorldBank_Economic_Context_Clean.csv` | Country | GDP average, ISO3, country, region, and income group. |
| `GBD_ISO3_Country_Mapping.csv` | GBD location | GBD country label mapped to WHO country label and ISO3, including mapping status. |
| `Breast_Cancer_Integrated_Dataset.csv` | GBD source record × country metadata | GBD records joined to survival and economic context for the shared country set. |
| `Breast_Cancer_Country_Year_Analysis.csv` | Country-year | Age-standardized annual epidemiological rates plus country-level survival, GDP, income group, and derived country metrics. |
| `Breast_Cancer_Country_Summary.csv` | Country | One-row-per-country survival, economic context, 1990–2023 rate changes, and income-group survival comparison. |

## Analytical fields in the country-year dataset

| Field | Meaning | Unit / interpretation |
|---|---|---|
| `iso3` | ISO3 country code. | Identifier |
| `location_name` | GBD country/location label. | Text |
| `year` | GBD estimate year. | 1990–2023 |
| `death_rate` | Age-standardized breast cancer death rate. | Rate as defined by GBD |
| `incidence_rate` | Age-standardized breast cancer incidence rate. | Rate as defined by GBD |
| `dalys_rate` | Age-standardized breast cancer DALYs rate. | Rate as defined by GBD |
| `survival_5y_pct` | WHO five-year net survival estimate. | Percent; fixed 2017–2021 period |
| `survival_lower_pct`, `survival_upper_pct` | WHO uncertainty bounds. | Percent |
| `gdp_per_capita_ppp` | Average GDP per capita PPP for 2017–2021. | Constant 2021 international dollars |
| `income_group` | World Bank income classification. | Category at collection time |
| `death_rate_change_pct` | Relative change in death rate from 1990 to 2023. | Percent change |
| `incidence_rate_change_pct` | Relative change in incidence rate from 1990 to 2023. | Percent change |
| `dalys_rate_change_pct` | Relative change in DALYs rate from 1990 to 2023. | Percent change |
| `income_group_survival_median` | Median survival estimate among countries in the same income group. | Percent |
| `survival_gap_vs_income_median_pp` | Country survival minus its income-group median. | Percentage points |

**Important:** country-level survival, GDP, income group, and 1990–2023 percentage-change fields repeat across the annual rows for a country. They are country-level attributes, not year-specific observations.
