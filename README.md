# Global Breast Cancer Analysis

An end-to-end data analysis and visualization project combining global breast cancer epidemiology, five-year survival estimates, and socioeconomic context across countries. The project uses Python and Jupyter for data preparation and statistical analysis, and Power BI for interactive exploration.

[![Data quality checks](https://github.com/ShirTroyna8/Breast-Cancer-Global-Analysis/actions/workflows/data-quality.yml/badge.svg)](https://github.com/ShirTroyna8/Breast-Cancer-Global-Analysis/actions/workflows/data-quality.yml)

![Power BI dashboard preview](Dashboard_Screenshots/Visualization%20Dashboard.png)

## At a glance

| | |
|---|---|
| **Geographic coverage** | 184 countries and territories represented in all three sources |
| **Epidemiological period** | 1990–2023 |
| **Survival period** | 2017–2021 |
| **Economic context** | GDP per capita PPP, average for 2017–2021 |
| **Analysis-ready dataset** | 6,256 country-year records |
| **Tools** | Python, Pandas, Jupyter Notebook, World Bank API, Power BI |

## Research questions

1. How did breast cancer incidence, mortality, and disability-adjusted life years (DALYs) change from 1990 to 2023?
2. How does five-year net survival differ across World Bank income groups?
3. How strongly is GDP per capita associated with five-year survival across countries?
4. Which countries have survival estimates notably above or below the median of their income group?

## Key findings

- **Strong positive association:** GDP per capita and five-year survival had a Spearman rank correlation of **0.855** across 184 countries.
- **Survival gap by income group:** mean five-year survival was **83.28%** in high-income countries and **38.51%** in low-income countries — a difference of **44.77 percentage points**.
- **Different country-level trajectories:** the unweighted mean of country age-standardized incidence rates increased by approximately **45.2%** between 1990 and 2023; mortality rates increased by approximately **17.8%**, and DALYs rates by approximately **19.0%**. These figures compare the average rate across the included countries in the first and last years; they are not population-weighted global changes.
- **Variation within income groups:** Nicaragua's survival estimate was **79.20%**, or **29.79 percentage points** above the median for its income group. Micronesia's estimate was **43.36%**, or **33.76 percentage points** below its income-group median.

These are descriptive findings. Correlation does not establish causation, and country-level averages should not be interpreted as population-weighted global estimates.

## Data sources

| Source | Data used | Period / role |
|---|---|---|
| [IHME – Global Burden of Disease Results](https://ghdx.healthdata.org/gbd-results-tool) | Breast cancer incidence, deaths, and DALYs | Annual estimates, 1990–2023 |
| [World Health Organization](https://www.who.int/data) | Five-year net survival estimates for women diagnosed with breast cancer, including uncertainty bounds | 2017–2021 |
| [World Bank – GDP per capita, PPP](https://api.worldbank.org/v2/indicator/NY.GDP.PCAP.PP.KD) | GDP per capita in constant 2021 international dollars | Average of available annual values for 2017–2021 |
| [World Bank – Country metadata](https://api.worldbank.org/v2/country?format=json&per_page=300) | Country names, regions, and income classifications | Metadata returned by the API at collection time |

**Important time-period distinction:** the GBD data is an annual time series. WHO survival and World Bank GDP are fixed-period country-level indicators for 2017–2021; they are not annual observations for every year from 1990 to 2023.

## Methodology

### 1. Source inspection and preparation

- Inspected the GBD source data, including dimensions, missing values, duplicate records, epidemiological measures, age groups, metrics, uncertainty bounds, and geographic/time coverage.
- Validated WHO survival estimates against the 0–100% range and checked that lower and upper uncertainty bounds contain the point estimate.
- Retrieved GDP per capita data from the World Bank API, averaged available values over 2017–2021 by ISO3 country code, and joined the result to country metadata.
- Preserved the GBD source records in the prepared working file. The GBD notebook performs data profiling, validation, and sorting; it does not remove observations. The “Clean” filename is retained for consistency with the project workflow.

### 2. Country mapping and integration

- Standardized geographic identifiers using ISO3 country codes.
- Mapped 193 GBD locations to ISO3 codes.
- Identified **184 countries and territories** represented across all three datasets.
- Used an inner join to create a consistent shared-country analytical scope.
- Produced an integrated dataset of **56,304 rows × 28 columns**.
- Filtered to age-standardized rates and pivoted deaths, incidence, and DALYs into separate measures.
- Produced an analysis-ready dataset of **6,256 rows × 19 columns**: 184 countries × 34 years, with complete 1990–2023 coverage.

### 3. Derived measures and statistical analysis

- **Percentage change by country:** calculated for each epidemiological measure as (value in 2023 / value in 1990 - 1) × 100.
- **Survival gap:** country five-year survival estimate minus the median survival estimate of its World Bank income group, expressed in percentage points.
- **Income-group comparisons:** calculated country-level mean and median survival estimates.
- **Association analysis:** calculated Pearson and Spearman correlations between GDP per capita and five-year survival. Spearman is used to describe the monotonic rank association.

## Repository structure

~~~text
Breast-Cancer-Global-Analysis/
├── Data/
│   ├── Raw/                 # Original source extracts
│   └── Processed/           # Prepared, mapped, integrated, and analysis files
├── Notebooks/               # Four notebooks, in workflow order
├── Dashboard_Screenshots/   # Power BI dashboard screenshots
├── README.md
├── requirements.txt
└── Visualization Report Breast Cancer.pbix
~~~

### Data files

**Raw data**
- [GBD_Breast_Cancer_Raw.csv](Data/Raw/GBD_Breast_Cancer_Raw.csv)
- [WHO_Breast_Cancer_Survival_Raw.csv](Data/Raw/WHO_Breast_Cancer_Survival_Raw.csv)
- [WorldBank_Economic_Context_Raw.csv](Data/Raw/WorldBank_Economic_Context_Raw.csv)

**Processed data**
- [GBD_Breast_Cancer_Clean.csv](Data/Processed/GBD_Breast_Cancer_Clean.csv) — validated and sorted GBD working copy; source records are retained.
- [WHO_Breast_Cancer_Survival_Clean.csv](Data/Processed/WHO_Breast_Cancer_Survival_Clean.csv) — standardized country-level survival estimates and uncertainty bounds.
- [WorldBank_Economic_Context_Clean.csv](Data/Processed/WorldBank_Economic_Context_Clean.csv) — GDP averages and country metadata.
- [GBD_ISO3_Country_Mapping.csv](Data/Processed/GBD_ISO3_Country_Mapping.csv) — GBD location-to-ISO3 mapping.
- [Breast_Cancer_Integrated_Dataset.csv](Data/Processed/Breast_Cancer_Integrated_Dataset.csv) — integrated source-level records.
- [Breast_Cancer_Country_Year_Analysis.csv](Data/Processed/Breast_Cancer_Country_Year_Analysis.csv) — primary country-year analytical dataset.
- [Breast_Cancer_Country_Summary.csv](Data/Processed/Breast_Cancer_Country_Summary.csv) — country-level summary.

## Notebooks

Run the notebooks in this order:

1. [01 – GBD Data Cleaning & Quality Checks](Notebooks/01_GBD_Data_Cleaning.ipynb)
2. [02 – WHO Survival Data Inspection](Notebooks/02_WHO_Data_Inspection.ipynb)
3. [03 – World Bank Economic Data Collection](Notebooks/03_WorldBank_Data_Inspection.ipynb)
4. [04 – Country Mapping, Data Integration & Analysis](Notebooks/04_Data_Integration.ipynb)

The notebooks document the data sources, processing decisions, validation checks, outputs, and analytical limitations.

## Run locally

### Requirements

- Python 3.10 or later recommended
- Internet connection for the World Bank API request in notebook 03
- Power BI Desktop to open and interact with the PBIX report (Windows)

### Setup

Clone the repository and open a terminal in the project folder:

~~~bash
git clone https://github.com/ShirTroyna8/Breast-Cancer-Global-Analysis.git
cd Breast-Cancer-Global-Analysis
~~~

Create and activate a virtual environment (recommended):

~~~bash
python -m venv .venv
~~~

Windows PowerShell:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

macOS / Linux:

~~~bash
source .venv/bin/activate
~~~

Install dependencies and launch JupyterLab:

~~~bash
pip install -r requirements.txt
jupyter lab
~~~

Open the notebooks from the Notebooks folder and run them in the numbered order above. The notebooks resolve the project root and use relative paths to read from Data/Raw and write to Data/Processed. Notebook 03 calls the public World Bank API and requires internet access. The Power BI report can be opened separately in Power BI Desktop.


## Data documentation

- [Data sources & provenance](Data/DATA_SOURCES.md) — source systems, indicators, periods, transformations, and interpretation boundaries.
- [Data dictionary](Data/DATA_DICTIONARY.md) — file-level descriptions, analytical grain, and key field definitions.

## Automated data-quality checks

The repository includes six regression tests for the committed analysis outputs. They check:

- Expected country and year coverage (184 countries × 34 years).
- One record per ISO3-country/year pair and complete annual coverage.
- Non-negative, finite epidemiological rates.
- Survival values within 0–100% and consistent uncertainty bounds.
- One-row-per-country summary output and presence of derived metrics.

Run from the repository root after installing the requirements:

```bash
pytest -q
```

These tests validate the committed processed snapshot. They do not replace re-running notebooks 01–04, inspecting source-data changes, or reviewing the assumptions behind the analysis.

## Reproducibility notes

- Use Python 3.10+ and run notebooks in numerical order.
- Notebook 03 uses the live World Bank API. Its output can change when the API's underlying data or classifications are revised.
- The committed processed CSVs represent the snapshot used for the published dashboard and reported findings.
- If you refresh source data, rerun notebook 04 and the automated tests, then review any changed country coverage or headline statistics before updating the dashboard and README findings.
- The Power BI file is a separate deliverable; the Python test suite does not validate visuals, DAX measures, relationships, or slicer behavior.

## Dashboard

The Power BI report includes:
- Annual trend analysis for incidence, mortality, and DALYs.
- Geographic comparison of five-year survival.
- GDP per capita versus five-year survival scatter plot.
- Survival comparisons by World Bank income group.
- Country-level comparison against the income-group survival median.
- Income-group filtering, country drill-through, and custom tooltips.

The year-range filter applies to the GBD annual trend analysis. It does not turn the fixed-period WHO survival and World Bank GDP measures into annual time series.

### Screenshots

| Main dashboard | Additional view |
|---|---|
| ![Main Power BI dashboard](Dashboard_Screenshots/Visualization%20Dashboard.png) | ![Dashboard view](Dashboard_Screenshots/Vis%202.png) |

[Browse all dashboard screenshots](Dashboard_Screenshots/)

[Open the Power BI report](Visualization%20Report%20Breast%20Cancer.pbix)

## Tools and skills demonstrated

- **Python:** Pandas, NumPy, requests, pathlib, data processing.
- **Data acquisition:** World Bank REST API.
- **Data quality:** profiling, missing-value and duplicate checks, range and uncertainty validation.
- **Data integration:** ISO3 mapping, joins, reshaping, country-level aggregation.
- **Analytics:** percentage-change calculations, descriptive statistics, Pearson and Spearman correlation.
- **Business intelligence:** Power BI, data modeling, KPIs, interactive filters, drill-through, and tooltips.
- **Documentation:** reproducible notebooks and project-level documentation.

## Limitations and interpretation

- **Modeled survival estimates:** some WHO country estimates are modeled rather than based directly on observed population-based cancer registry data. Uncertainty bounds should be considered when interpreting country differences.
- **Different reporting periods:** GBD trends cover 1990–2023, while survival and GDP refer to 2017–2021. Their relationship is cross-sectional, not a year-by-year causal analysis.
- **Shared-country coverage:** the inner join limits the integrated analysis to 184 countries and territories represented in all three sources.
- **Unweighted averages:** country-level means give each included country equal weight. They are not population-weighted global estimates.
- **Income classifications:** the World Bank income group is taken from the country metadata available at collection time and is not a historical classification for every year in the GBD series.
- **No causal inference:** GDP and survival may be associated, but the analysis does not isolate the effects of screening, stage at diagnosis, treatment access, healthcare capacity, or other factors.

## Project contribution

This was a collaborative academic project. My contribution covered the analytical workflow, including source-data inspection and preparation, country-code mapping and integration, exploratory and statistical analysis, and development of the interactive Power BI dashboard and its supporting documentation.

---

*Academic data analysis and visualization project.*
