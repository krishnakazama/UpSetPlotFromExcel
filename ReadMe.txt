# UpSet Plot Generator from Excel

This script reads an Excel file containing sets of protein IDs (or any items) and generates an [UpSet plot](https://calmabiding.me/upsetplot-docs/) showing the intersections between the sets.

## 📦 Requirements

Install required Python packages:

```bash
pip install -r requirements.txt


python PlotUpset.py --excel path_to_your_excel_file.xlsx --out output_directory
