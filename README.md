🏡 Property Price Analyzer

A Python-powered web application that analyses property listing data and generates professional Excel reports.

🚀 Live Demo

"Launch Property Price Analyzer" (https://property-price-analyzer-useveap5xcs9pxmvu6sqgf.streamlit.app/)

📌 Project Overview

Property Price Analyzer helps users organise property listing data, compare property prices across postcodes and bedroom counts, and generate downloadable Excel reports.

Built with Python, Streamlit and Pandas, the application provides a simple interface for turning CSV property data into useful market comparisons.

✨ Key Features

- Upload property listings through CSV files.
- Validate uploaded data and check required fields.
- Preview property listings in an interactive table.
- Calculate average, minimum and maximum property prices.
- Compare property prices by postcode.
- Analyse prices by number of bedrooms.
- Display postcode price comparisons using charts.
- Generate downloadable, professionally formatted Excel reports.
- Export property listings and summary data into separate Excel sheets.
- Include clickable property links where provided in the CSV.

🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- OpenPyXL

📊 How to Use

1. Open the live application.
2. Upload a CSV file containing property data.
3. Review the uploaded property listings.
4. Click Generate Property Report.
5. Review the price analysis and chart.
6. Download the generated Excel report.

📁 Required CSV Columns

The uploaded CSV should contain:

Column| Description
borough| Property borough
postcode| Property postcode
bedrooms| Number of bedrooms
price| Property asking price
link| Property listing URL

⚙️ Run Locally

Install the required packages:

pip install -r requirements.txt

Run the application:

streamlit run app.py

📷 Screenshots

Screenshots of the application and its analysis results are included in this project portfolio.

⚠️ Data Disclaimer

The included demonstration dataset uses synthetic sample property records and placeholder URLs. No live Rightmove listings have been scraped or collected. The application is designed to work with appropriately authorised or user-provided property data.

👨‍💻 Project Purpose

This project demonstrates practical Python development, data processing, validation, visualisation, Excel automation and web application deployment.
