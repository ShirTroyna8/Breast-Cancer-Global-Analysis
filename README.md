# Global Breast Cancer Analysis

## Overview
This project explores global breast cancer trends, survival outcomes, and socioeconomic differences using epidemiological, survival, and economic data.

The analysis combines data from the Institute for Health Metrics and Evaluation (IHME), the World Health Organization (WHO), and the World Bank to identify trends and differences across countries.

## Research Objectives
- Analyze global breast cancer incidence, mortality, and DALYs trends from 1990 to 2023.
- Compare five-year net survival rates across World Bank income groups.
- Examine the relationship between GDP per capita and breast cancer survival.
- Identify countries with survival rates above or below their income-group median.

## Data Sources
- **IHME – Global Burden of Disease 2023:** Incidence, mortality, and DALYs data.
- **WHO:** Five-year net survival estimates for women diagnosed between 2017 and 2021.
- **World Bank:** GDP per capita (PPP) and country income classifications.

## Methodology
- Data cleaning and validation.
- Country-level integration using ISO3 country codes.
- Analysis of age-standardized epidemiological rates.
- Calculation of percentage changes and survival gaps relative to income-group medians.
- Spearman correlation analysis between GDP per capita and survival rates.

## Key Findings
- Higher-income countries generally demonstrate higher five-year survival rates.
- A strong positive association was observed between GDP per capita and survival (Spearman correlation: 0.855).
- Average survival differed substantially between high-income and low-income groups.
- Significant differences were identified between countries within the same income group.

## Dashboard
The interactive Power BI dashboard includes:
- Global trend analysis.
- Country-level comparisons.
- Geographic survival distribution.
- GDP per capita vs. survival analysis.
- Country-level drill-through and custom tooltips.

## Tools
- Microsoft Power BI
- Power Query
- DAX
- Data Cleaning and Integration
- Statistical Analysis

## Limitations
Some WHO survival values are modeled estimates rather than direct registry observations. The datasets cover different time periods, and the observed associations do not establish causation.

## Project Files
- `Breast Cancer Dashboard.pbix` – Interactive Power BI dashboard.
- `Dashboard_Screenshots/` – Dashboard screenshots.

---

*Academic data visualization project.*
