
# Sales Operations & Data Validation Dashboard

A Python-based interactive dashboard for analyzing sales data, identifying data quality issues, and generating business insights.

## Features

- Upload CSV and Excel files
- Preview uploaded datasets
- Detect missing values
- Identify duplicate records
- Calculate total sales and average order value
- Analyze product-wise sales
- Visualize region-wise sales distribution
- Generate descriptive statistical summaries
- Remove duplicate and incomplete records
- Download cleaned datasets

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- OpenPyXL

## Project Structure

```text
Sales-Operations-Data-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
└── data/
    └── sample_sales.csv
```

## Installation

Clone the repository:

```bash
git clone https://github.com/k-keerthipriya/Sales-Operations-Data-Analyzer.git
```

Navigate to the project folder:

```bash
cd Sales-Operations-Data-Analyzer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## Sample Dataset

A sample sales dataset is included in the `data` folder for testing.

## Future Improvements

- Advanced sales forecasting
- Interactive date filters
- Automated PDF report generation
- More comprehensive data validation rules

## Author

Keerthi Priya Konduru
