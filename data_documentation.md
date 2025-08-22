Data Documentation
Dataset Overview
This document describes the structure and contents of the vehicle registration datasets used in the analytics dashboard.

Files Description
1. vehicle_registration_data.csv
Purpose: Primary dataset containing monthly vehicle registration records
Records: 23,115 entries
Time Range: January 2020 to July 2025

Column Structure:

date: Registration month (YYYY-MM-DD format)

year: Year (2020-2025)

month: Month (1-12)

quarter: Quarter (Q1-Q4)
state: Indian state name

vehicle_category: Vehicle type (2W, 3W, 4W)

manufacturer: Manufacturer name

registrations: Number of registrations (integer)
Sample Data:
date,year,month,quarter,state,vehicle_category,manufacturer,registrations
2020-01-31,2020,1,Q1,Maharashtra,2W,HERO MOTOCORP LTD,60569
2020-01-31,2020,1,Q1,Tamil Nadu,2W,HERO MOTOCORP LTD,70499
2. yearly_growth_data.csv
Purpose: Year-over-year growth analysis by manufacturer and category
Records: 138 entries
Calculation: YoY Growth % = (Current Year - Previous Year) / Previous Year × 100

Column Structure:

year: Analysis year

vehicle_category: Vehicle type (2W, 3W, 4W)

manufacturer: Manufacturer name

registrations: Total yearly registrations

yoy_growth: Year-over-year growth percentage

3. quarterly_growth_data.csv
Purpose: Quarter-over-quarter growth analysis by manufacturer and category
Records: 529 entries
Calculation: QoQ Growth % = (Current Quarter - Previous Quarter) / Previous Quarter × 100

Column Structure:

year: Year

quarter: Quarter (Q1-Q4)

vehicle_category: Vehicle type (2W, 3W, 4W)

manufacturer: Manufacturer name

registrations: Total quarterly registrations

qoq_growth: Quarter-over-quarter growth percentage

Data Generation Methodology
Base Volumes (Monthly)
2-Wheeler: ~1.2 million registrations/month

3-Wheeler: ~80,000 registrations/month

4-Wheeler: ~280,000 registrations/month

Market Share Distribution
Based on industry reports and official data:

2-Wheeler Market:

Hero MotoCorp: 35%

Honda Motorcycle: 25%

TVS Motor: 15%

Bajaj Auto: 12%

Others: 13%

3-Wheeler Market:

Bajaj Auto: 45%

Mahindra & Mahindra: 25%

TVS Motor: 12%

Others: 18%

4-Wheeler Market:

Maruti Suzuki: 42%

Hyundai: 16%

Tata Motors: 14%

Mahindra & Mahindra: 8%

Others: 20%

Growth Patterns Applied
2020-2021: COVID-19 impact (20% reduction)

2022: Recovery phase (15% growth)

2023: Steady growth (8% growth)

2024: Moderate growth (6% growth)

2025: Market maturation (4% growth)

Seasonality Factors
Peak Season (Oct-Mar): +15% seasonal boost

Monsoon Season (Jul-Sep): -15% seasonal reduction

Regular Months: Baseline volumes

Data Quality Notes
All registration numbers are positive integers

No missing values in core columns

Geographic coverage includes 15 major Indian states

Time series is continuous with monthly granularity

Growth calculations handle edge cases (division by zero, etc.)

Usage Guidelines
Filter data appropriately based on analysis requirements

Consider seasonal variations when interpreting trends

Cross-reference multiple metrics for comprehensive analysis

Use growth percentages alongside absolute numbers for context