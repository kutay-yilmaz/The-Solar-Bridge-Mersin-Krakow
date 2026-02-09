# Comparative Solar Irradiance Analysis: Mersin (TR) and Krakow (PL)

This project presents a technical comparison of solar energy potential between Mersin, Turkey and Krakow, Poland, using daily data from the NASA POWER API for the year 2024.

## Motivation and Objective
Having personally experienced the climates of both Mersin, where I currently reside, and Krakow, where I have spent significant time, the contrast in solar intensity and daylight patterns was immediately apparent. As an Electrical and Electronics Engineering student, I sought to bridge this personal observation with a data-driven engineering analysis.

The primary objective of this study is to quantify the irradiance gap between these two geographical points (36.65°N vs 50.06°N). Understanding this difference is essential for designing efficient photovoltaic systems and managing energy expectations when transitioning between high and low latitude regions.

## Data Analysis Results (2024)
The following metrics were calculated using daily solar data points:

| Metric | Mersin, Turkey | Krakow, Poland |
| :--- | :--- | :--- |
| **Annual Total Radiation** | 1817.57 kWh/m²/year | 1155.56 kWh/m²/year |
| **Highest Monthly Average** | 8.01 kWh/m²/day (June) | 5.92 kWh/m²/day (May) |
| **Lowest Monthly Average** | 2.04 kWh/m²/day (Jan) | 0.32 kWh/m²/day (Jan) |

**Conclusion:** The annual solar potential in Mersin is approximately 57.3% higher than in Krakow. The data confirms the visual observations made on-site, particularly regarding the sharp decline in solar availability in Krakow during the winter months.

## Visualization
The chart below shows the monthly irradiance trends, highlighting the diverging paths of solar energy availability in both cities:

![Solar Comparison](solar_comparison_plot.png)

## Technical Implementation
* **Language:** Python 3.13
* **Data Source:** NASA POWER API
* **Libraries:** * `Requests` for automated data retrieval.
  * `Pandas` for data processing and monthly resampling.
  * `Matplotlib` for professional visualization.

## Instructions
To replicate the analysis:
1. Install dependencies: `pip install -r requirements.txt`
2. Run the script: `python solar_bridge.py`

---
**Author:** İsmail Kutay Yılmaz
*Electrical and Electronics Engineering Student*
