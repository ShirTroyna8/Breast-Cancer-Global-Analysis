# Global Breast Cancer Analysis

An interactive Power BI project exploring global breast cancer trends, five-year survival outcomes, and socioeconomic differences across countries.

![Power BI dashboard preview](Dashboard_Screenshots/Visualization%20Dashboard.png)

## Project Overview

This project combines epidemiological, survival, and economic data to examine:
- Breast cancer incidence, mortality, and disability-adjusted life years (DALYs) from 1990 to 2023.
- Differences in five-year net survival across World Bank income groups.
- The association between GDP per capita and five-year survival.
- Countries whose survival outcomes are above or below their income-group median.

## Data Sources

- **IHME – Global Burden of Disease 2023:** Incidence, mortality, and DALYs data for 1990–2023.
- **World Health Organization (WHO):** Five-year net survival estimates for women diagnosed during 2017–2021.
- **World Bank:** GDP per capita (PPP, constant 2021 international dollars) and income classifications.

## Methodology

1. Cleaned and validated the source datasets.
2. Integrated country-level data using ISO3 country codes.
3. Used age-standardized rates for epidemiological comparisons across countries.
4. Calculated percentage changes in incidence, mortality, and DALYs, and survival gaps relative to income-group medians.
5. Examined the relationship between GDP per capita and survival using Spearman rank correlation.
6. Developed an interactive Power BI dashboard with filters, country-level drill-through, and custom tooltips.

## Key Findings

- The analysis includes **184 countries and territories**.
- The Spearman correlation between GDP per capita and five-year survival was **0.855**, indicating a strong positive association.
- Mean five-year survival was **83.28%** in high-income countries and **38.51%** in low-income countries — a difference of **44.77 percentage points**.
- Country-level results varied substantially within the same income group.

*The reported averages are unweighted country-level averages, not population-weighted global estimates. Correlation does not establish causation.*

## Dashboard Features

- Global trends in incidence, mortality, and DALYs (1990–2023).
- Geographic comparison of five-year survival.
- GDP per capita vs. survival scatter plot.
- Income-group comparisons and country-level outliers.
- Country Details drill-through and custom tooltips.

### Dashboard Screenshots

| Main dashboard | Country-level analysis |
|---|---|
| ![Main dashboard](Dashboard_Screenshots/Visualization%20Dashboard.png) | ![Country analysis](Dashboard_Screenshots/Vis%202.png) |

[View all dashboard screenshots](Dashboard_Screenshots/)

## My Contribution

I contributed to the end-to-end analytical workflow, including:
- Data cleaning, validation, and preparation.
- Integration of epidemiological, survival, and economic datasets using country codes.
- Exploratory and statistical analysis, including KPI and correlation calculations.
- Development of the interactive Power BI dashboard, including visualizations, filters, drill-through, and tooltips.
- Documentation of the methodology, findings, and limitations.

This was a collaborative academic project.

## Tools & Skills

- Microsoft Power BI
- Power Query
- DAX
- Data Cleaning & Transformation
- Data Integration (ISO3 country mapping)
- Exploratory Data Analysis
- Statistical Analysis (Spearman correlation)
- Data Visualization & Dashboard Design

## Limitations

Some WHO survival values are modeled estimates rather than direct cancer-registry observations. The source datasets cover different time periods, and the analysis does not establish causal relationships. The analysis is limited to the 184 countries and territories included after data integration.

## Project Files

- [Power BI dashboard (.pbix)](Visualization%20Report%20Breast%20Cancer.pbix)
- [Dashboard screenshots](Dashboard_Screenshots/)

---

*Academic data visualization project.*
