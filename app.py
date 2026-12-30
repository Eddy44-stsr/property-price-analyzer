
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO

from openpyxl import load_workbook
from openpyxl.drawing.image import Image
from copy import copy

st.set_page_config(
    page_title="Property Price Analyzer",
    page_icon="🏡",
    layout="wide"
)

st.title("🏡 Property Price Analyzer")
st.write("Upload property data and generate professional Excel reports.")

uploaded_file = st.file_uploader(
    "Upload your property CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.success(f"Successfully uploaded {len(data)} properties!")

    st.subheader("Property Listings")
    st.dataframe(data, use_container_width=True)

    if st.button("Generate Property Report"):

        required = ["borough", "postcode", "bedrooms", "price", "link"]

        if not all(col in data.columns for col in required):
            st.error("Your CSV is missing required columns.")

        elif data[required].isnull().any().any():
            st.error("Your CSV contains empty required fields.")

        elif not pd.api.types.is_numeric_dtype(data["price"]) or not pd.api.types.is_numeric_dtype(data["bedrooms"]):
            st.error("Prices and bedrooms must be numeric.")

        elif (data["price"] <= 0).any() or (data["bedrooms"] <= 0).any():
            st.error("Prices and bedrooms must be positive.")

        else:
            postcode_summary = data.groupby("postcode")["price"].agg(
                ["count", "mean", "min", "max"]
            )

            bedroom_summary = data.groupby("bedrooms")["price"].agg(
                ["count", "mean", "min", "max"]
            )

            postcode_summary.columns = [
                "Properties", "Average Price", "Minimum Price", "Maximum Price"
            ]

            bedroom_summary.columns = [
                "Properties", "Average Price", "Minimum Price", "Maximum Price"
            ]

            st.success("Data validation successful!")

            st.subheader("Average Prices by Postcode")
            st.bar_chart(postcode_summary["Average Price"])

            output = BytesIO()

            with pd.ExcelWriter(output, engine="openpyxl") as writer:
                data.to_excel(writer, sheet_name="Property Listings", index=False)
                postcode_summary.to_excel(writer, sheet_name="Postcode Summary")
                bedroom_summary.to_excel(writer, sheet_name="Bedroom Summary")

            output.seek(0)

            workbook = load_workbook(output)

            for sheet in workbook.worksheets:
                sheet.freeze_panes = "A2"

                for cell in sheet[1]:
                    new_font = copy(cell.font)
                    new_font.bold = True
                    cell.font = new_font

                for column in sheet.columns:
                    max_length = max(len(str(c.value or "")) for c in column)
                    sheet.column_dimensions[
                        column[0].column_letter
                    ].width = max_length + 3

            sheet = workbook["Property Listings"]
            price_column = data.columns.get_loc("price") + 1
            link_column = data.columns.get_loc("link") + 1

            for row in range(2, sheet.max_row + 1):
                sheet.cell(row, price_column).number_format = '£#,##0'

                link_cell = sheet.cell(row, link_column)
                if isinstance(link_cell.value, str) and link_cell.value.startswith("http"):
                    link_cell.hyperlink = link_cell.value
                    link_cell.style = "Hyperlink"

            sheet.auto_filter.ref = sheet.dimensions

            for name in ["Postcode Summary", "Bedroom Summary"]:
                sheet = workbook[name]

                for row in sheet.iter_rows(min_row=2):
                    for cell in row[2:]:
                        cell.number_format = '£#,##0'

            final_file = BytesIO()
            workbook.save(final_file)
            final_file.seek(0)

            st.success("Your property report is ready!")

            st.download_button(
                label="Download Excel Report",
                data=final_file.getvalue(),
                file_name="Property_Report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
