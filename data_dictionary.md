# Data dictionary

**Dataset:** `algorithmic_poverty_data.csv`  
**Study:** Algorithmic Poverty: Conceptualising a New Dimension of Socioeconomic Deprivation in the Age of Artificial Intelligence  
**Author:** Naveen Kumar Samuel Kori

The file contains 21 purposively selected economies and 22 variables. The national comparison is descriptive and is not a representative global ranking. The structural risk score (SRS) is distinct from the proposed individual-level Algorithmic Poverty Index (API).

## Input variables

| Column | Definition | Unit / source |
|---|---|---|
| `economy` | Economy name | Text |
| `iso3` | Three-letter economy code | ISO 3166-1 alpha-3 |
| `poverty_8_30_pct` | Population below USD 8.30 a day, 2021 PPP | Percent; WDI SI.POV.UMIC |
| `poverty_year` | Reported welfare observation year, shared by the three poverty lines | Year (2018–2025) |
| `internet_users_pct` | Individuals using the internet | Percent; WDI IT.NET.USER.ZS (ITU) |
| `internet_year` | Internet-use observation year | Year (2024–2025) |
| `gdp_2025_top10_rank` | Rank by 2025 nominal GDP among the ten largest economies | WDI NY.GDP.MKTP.CD; blank outside the top ten |
| `poverty_3_00_pct` | Population below USD 3.00 a day, 2021 PPP | Percent; WDI SI.POV.DDAY |
| `poverty_4_20_pct` | Population below USD 4.20 a day, 2021 PPP | Percent; WDI SI.POV.LMIC |

## Derived variables

Let P be `poverty_8_30_pct`, Q be `internet_exclusion_pct`, and P3 and P4.2 be the poverty rates at USD 3.00 and USD 4.20, respectively.

| Column | Calculation / definition |
|---|---|
| `internet_exclusion_pct` | 100 − internet_users_pct |
| `risk_equal` | (P + Q) / 2 |
| `rank_equal` | Descending sample rank of risk_equal |
| `risk_poverty_one_third` | (P + 2Q) / 3 |
| `rank_poverty_one_third` | Descending sample rank of risk_poverty_one_third |
| `risk_poverty_two_thirds` | (2P + Q) / 3 |
| `rank_poverty_two_thirds` | Descending sample rank of risk_poverty_two_thirds |
| `risk_3_00` | (P3 + Q) / 2 |
| `rank_3_00` | Descending sample rank of risk_3_00 |
| `risk_4_20` | (P4.2 + Q) / 2 |
| `rank_4_20` | Descending sample rank of risk_4_20 |
| `illustrative_overlap_lower` | max(0, P + Q − 100) |
| `illustrative_overlap_upper` | min(P, Q) |

Risk scores range from 0 to 100. Rank 1 denotes the highest score. Ranks use unrounded values, with exact ties sharing a rank. The manuscript displays scores to one decimal using round-half-up. The overlap columns are numerical illustrations only: mixed observation years mean that they are not established empirical bounds for a single year's population.

## Source series and provenance

- World Bank WDI, [USD 8.30 poverty line](https://data.worldbank.org/indicator/SI.POV.UMIC)
- World Bank WDI, [USD 3.00 poverty line](https://data.worldbank.org/indicator/SI.POV.DDAY)
- World Bank WDI, [USD 4.20 poverty line](https://data.worldbank.org/indicator/SI.POV.LMIC)
- World Bank WDI / ITU, [internet use](https://data.worldbank.org/indicator/IT.NET.USER.ZS)
- World Bank WDI, [GDP, current US dollars](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD)
- World Bank [Poverty and Inequality Platform](https://pip.worldbank.org/)

The observations reproduce the values reported in the study, which used WDI mirrors including OneStats and supplementary sources for Tanzania (World Bank country profile, poverty brief and PiSpace). See the manuscript references for further source details. The evidence cutoff is 29 December 2026. This compilation is not an archived extract of the original WDI series, and source revisions may produce different values.

## Reproduction

Place `calculations.py` and `algorithmic_poverty_data.csv` in the same directory. With Python 3.10 or later installed, run:

```sh
python calculations.py
```

The script uses the standard library only. It checks the stored derived columns against recalculated values and reports all five specifications, India's ranks under age restrictions, and sample Pearson correlations. No internet connection is required. This reproduces the reported calculations, not an independent verification of the source observations.

## Interpretation and reuse

Neither poverty nor internet exclusion alone establishes AI capability deprivation. The scores do not estimate algorithmic poverty prevalence, AI affordability, AI skills or causal effects. No individual-level or primary survey data are included. Refer to the original providers' terms and attribution requirements when reusing their data.
