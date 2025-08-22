# Vehicle Registration Analytics Dashboard

## Overview

This interactive dashboard provides comprehensive analytics on Indian vehicle registration data from 2020 to 2025. Built with Streamlit and Plotly, it offers investor-focused insights into vehicle category trends, manufacturer performance, and growth metrics using official and simulated datasets related to the Vahan Dashboard.

---

## Features

- **Dynamic Filtering:** Filter data by year range, vehicle category (2W/3W/4W), manufacturers, and states.
- **Key Metrics:** Total registrations, average Year-over-Year (YoY) growth, average Quarter-over-Quarter (QoQ) growth, and market leaders.
- **Trend Visualization:** Interactive line charts showing registrations trends and growth rates by vehicle category.
- **Manufacturer Analytics:** Top 10 manufacturers by registrations and YoY growth heatmap.
- **Geographic Analysis:** State-wise registration volume chart.
- **Growth Tables:** Sortable, styled tables for detailed YoY and QoQ growth analysis.

---

## Data Description

The dashboard analyzes three main datasets:

1. **vehicle_registration_data.csv**  
   Monthly registration counts from 2020 to 2025, segmented by vehicle category (2W, 3W, 4W), manufacturer, and Indian state.

2. **yearly_growth_data.csv**  
   Year-over-Year growth analysis aggregated per manufacturer and category.

3. **quarterly_growth_data.csv**  
   Quarter-over-Quarter growth analysis aggregated per manufacturer and category.

The data is based on official Vahan Dashboard statistics and includes simulated growth patterns and market share distributions for a realistic investor-focused analysis.

---

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone this repository:**


2. **Create and activate a Python virtual environment (optional but recommended):**

- On Windows:

  ```
  python -m venv venv
  venv\Scripts\activate
  ```

- On macOS/Linux:

  ```
  python3 -m venv venv
  source venv/bin/activate
  ```

3. **Install dependencies:**

pip install -r requirements.txt

4. **Run the dashboard:**

streamlit run app.py

5. **Access the app:**

Open the URL shown in the terminal (usually `http://localhost:8501`) in your web browser.

---

## Project Structure
vehicle-registration-dashboard/
├── app.py # Main Streamlit application
├── vehicle_registration_data.csv # Monthly registration dataset
├── yearly_growth_data.csv # Year-over-Year growth data
├── quarterly_growth_data.csv # Quarter-over-Quarter growth data
├── requirements.txt # Python dependencies
├── README.md # This file
└── (other optional files)



---

## Notes

- The static HTML/CSS/JavaScript files from earlier versions are **not required** for this Python Streamlit dashboard.
- The Python scripts handle all data processing, visualization, and UI rendering.
- For any data updates, replace CSV files accordingly and restart the app.

---

## License

This project is provided as-is for educational and demonstration purposes.

---

## Contact

For questions or support, please open an issue on this GitHub repository.

---

*Built with Streamlit and Plotly for effective vehicle registration market insights.*
