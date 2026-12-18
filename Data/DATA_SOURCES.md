# Data Sources & Provenance

This document records the source systems, indicators, periods, transformations, and interpretation boundaries used in the project.

## 1. IHME — Global Burden of Disease (GBD)

- **Source:** [GBD Results Tool](https://ghdx.healthdata.org/gbd-results-tool)
- **Project file:** `Data/Raw/GBD_Breast_Cancer_Raw.csv`
- **Measures:** breast cancer incidence, deaths, and disability-adjusted life years (DALYs).
- **Period:** annual estimates, 1990–2023.
- **Dimensions retained in the source extract:** location, year, measure, age group, metric, estimate, and uncertainty bounds.
- **Analytical selection:** age-standardized rates are used for the country-year trend analysis.
- **Preparation:** source records are profiled and validated, then sorted into `Data/Processed/GBD_Breast_Cancer_Clean.csv`. The notebook does not remove source observations.

## 2. World Health Organization (WHO)

- **Source:** [WHO data portal](https://www.who.int/data)
- **Project file:** `Data/Raw/WHO_Breast_Cancer_Survival_Raw.csv`
- **Indicator:** five-year net survival (%) for women diagnosed with breast cancer.
- **Period:** 2017–2021.
- **Key fields:** country, ISO3 code, WHO region, point estimate, lower and upper uncertainty bounds.
- **Preparation:** selected fields are renamed to consistent analytical names and exported to `Data/Processed/WHO_Breast_Cancer_Survival_Clean.csv`.
- **Interpretation:** some country estimates are modeled rather than directly observed through population-based cancer registries. The point estimates and uncertainty bounds should be interpreted with this limitation in mind.

## 3. World Bank

- **GDP indicator:** [GDP per capita, PPP (constant 2021 international dollars), NY.GDP.PCAP.PP.KD](https://api.worldbank.org/v2/indicator/NY.GDP.PCAP.PP.KD)
- **Country metadata:** [World Bank country API](https://api.worldbank.org/v2/country?format=json&per_page=400)
- **Project file:** `Data/Raw/WorldBank_Economic_Context_Raw.csv`
- **Period:** GDP observations for 2017–2021, averaged by ISO3 country code.
- **Metadata:** country name, region, and income group returned by the World Bank API when the notebook is run.
- **Preparation:** countries without a valid country record or income classification are excluded from the analysis-ready file, exported to `Data/Processed/WorldBank_Economic_Context_Clean.csv`.
- **Reproducibility note:** this notebook calls a live API. Country metadata and income classifications can change over time; a later run may therefore produce slightly different results from the committed snapshot.

## 4. Geographic integration

- **Primary key:** ISO3 country code.
- **Mapping:** GBD location names are mapped to WHO country codes using normalized country names and explicit aliases. The mapping is exported to `Data/Processed/GBD_ISO3_Country_Mapping.csv` for auditability.
- **Shared scope:** an inner join retains the 184 countries and territories represented in all three source datasets in the committed analytical snapshot.
- **Integrated output:** `Breast_Cancer_Integrated_Dataset.csv` (56,304 rows × 28 columns).
- **Analysis output:** `Breast_Cancer_Country_Year_Analysis.csv` (6,256 rows × 19 columns; 184 countries × 34 years).
- **Country summary:** `Breast_Cancer_Country_Summary.csv` (one record per country).

## 5. Important interpretation boundaries

1. GBD annual epidemiological trends cover 1990–2023; WHO survival and GDP are country-level indicators for 2017–2021. They are not annual time series aligned to every GBD year.
2. Country-level averages in the project are unweighted unless explicitly stated otherwise. They are not population-weighted global estimates.
3. The GDP–survival analysis is descriptive and cross-sectional. Correlation does not establish causation.
4. The integrated analysis covers the intersection of the three sources, not every location available in any one source.
5. World Bank income groups reflect the metadata returned at collection time, not a historical income classification for every year in the GBD series.

## 6. Re-running and provenance

Run notebooks 01–04 in numerical order. Notebooks 01, 02, and 04 use the committed source and processed files; notebook 03 retrieves current World Bank data from the public API and overwrites its raw and processed World Bank outputs. For strict reproduction of the committed snapshot, retain the committed CSV files and note the date of any fresh API retrieval.
