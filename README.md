# ed-length-of-stay-analytics
Exploratory analysis of Emergency Department (ED) attendance data (April 2020 – March 2025) examining attendance trends, four-hour target breaches (LOS_Minutes > 240), and variations in length of stay across arrival mode, departure mode, and clinical specialty to deliver an evidence-based operational briefing.


# ed-length-of-stay-analytics

Exploratory analysis of Emergency Department (ED) attendance records (April 2020 – March 2025) examining attendance growth, four-hour target breaches (`LOS_Minutes > 240`), and pathway bottlenecks across arrival modes, departure outcomes, and clinical specialties.

## Overview

This project investigates operational factors influencing Emergency Department Length of Stay (`LOS_Minutes`) and four-hour target performance (`4HourBreach`) using a sample of ED attendance data covering **April 2020 to March 2025**. Raw records were converted to CSV format, loaded into Python via Jupyter Notebook, and cleaned prior to analysis through missing-value handling, data-type and format standardisation, and datetime parsing.

## Key Findings

### 1. Attendance & Four-Hour Breach Trends Over Time
* **Post-Pandemic Volume Growth:** Following a dip during the pandemic, ED attendances rose steadily across the observed period, with **2025** reflecting partial-year records up to March.
* **Congestion & Target Breaches:** Four-hour breaches increased in parallel with rising patient attendances, demonstrating a clear link between department congestion and delayed care delivery (*Figures 1 and 2*).

### 2. Operational & Pathway Drivers
* **Arrival & Departure Modes:** Ambulance arrivals experience substantially higher four-hour breach rates than walk-in attendances, while inpatient admissions represent the single largest contributor to four-hour breaches—likely driven by downstream inpatient bed waits (*Figures 3 and 4*).
* **Specialty Volume vs. Bottlenecks:** While the Emergency Department manages the highest overall patient volume across all specialties, **Medicine** represents the primary bottleneck for four-hour breaches, recording a median Length of Stay (`median_LOS`) of **527 minutes (~8.8 hours)** (*Figures 3 and 4*).

## Future Exploration

With additional analytical time, the investigation would expand to examine:
* **Arrival Time-of-Day Patterns:** Hourly arrival distributions to evaluate how clinical shift staffing aligns with peak ED patient inflows.
* **ED Sub-Interval Journey Timings:** Granular stage durations such as time to triage and time to clinical decision to pinpoint specific internal workflow bottlenecks.
* **Inpatient Bed Occupancy:** Hospital bed occupancy rates to quantify how downstream inpatient capacity correlates with ED four-hour breaches.

## Scalability & Data Engineering Roadmap

* **Chunked Data Ingestion:** As multi-year attendance volumes scale, transition from single-file CSV ingestion to a chunked processing pipeline to optimise memory usage during cleaning and transformation.
* **Structured JSON & Cloud Integration:** Parse cleaned attendance records into structured JSON formats to accommodate nested patient-journey timestamps and support seamless ingestion into cloud data lakes or predictive modelling APIs.

## Tools & Technologies

* **Language & Environment:** Python 3, Jupyter Notebook
* **Libraries:** `pandas`, `NumPy`, `Matplotlib`, `Seaborn`



<img width="806" height="195" alt="image" src="https://github.com/user-attachments/assets/70a4dd03-b2dd-4817-aa3c-bb26845280b4" />


<img width="940" height="464" alt="image" src="https://github.com/user-attachments/assets/14a356b0-b035-4168-88bc-79826c0b37ae" />





<img width="880" height="730" alt="image" src="https://github.com/user-attachments/assets/a5588219-0272-48c7-b4ad-172bd4ed5731" />


<img width="940" height="458" alt="image" src="https://github.com/user-attachments/assets/d10772c4-6ee9-4e86-be19-57690707ceca" />

