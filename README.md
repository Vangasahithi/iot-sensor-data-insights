# IoT Sensor Data Insights

## Overview

An exploratory data analysis project using synthetic IoT sensor data to identify sensor trends, abnormal readings, and basic system performance indicators.

## Objective

The project demonstrates how IoT sensor data can be cleaned, analyzed, and visualized using Python and Pandas to generate actionable insights.

## Dataset

The dataset contains 500 simulated sensor readings with:

- Temperature
- Humidity
- Sound level
- Motion detection
- Battery percentage
- Temperature status

> **Note:** The dataset is synthetic and was created for portfolio and educational purposes. It does not represent data collected from a real deployed IoT device.
## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Power BI
- Exploratory Data Analysis
- IoT Sensor Data
## Analysis Performed

- Inspected and validated IoT sensor data using Python and Pandas
- Checked for missing values and data quality issues
- Calculated descriptive statistics
- Analyzed temperature, humidity, sound, motion, and battery trends
- Identified potential temperature anomalies using the IQR method
- Created visualizations using Matplotlib
- Built a Power BI dashboard to present sensor trends and performance insights


## Key Results

| Metric | Result |
|---|---:|
| Sensor Records | 500 |
| Average Temperature | 27.06 °C |
| Average Humidity | 62.32% |
| Average Sound | 42.97 dB |
| Average Battery | 88.96% |
| Motion Detection Rate | 17.4% |
| Abnormal Temperature Status Readings | 14 |

## Visualization

### Temperature Trend

![Temperature Trend](outputs/temperature_trend.png)

## Project Structure

```text
iot-sensor-data-insights/
│
├── README.md
│
├── data/
│   └── iot_sensor_data.csv
│
├── analysis/
│   └── sensor_analysis.py
│
└── outputs/
    └── temperature_trend.png
