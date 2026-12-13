# DataLens

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**DataLens** is an interactive, menu-driven data analysis application built with Python and pandas. It allows users to import CSV data, search and filter records, clean datasets, calculate descriptive statistics, and export the processed data without requiring a graphical interface.

## Features

- Import CSV files into a pandas DataFrame
- View complete or standard DataFrame output
- Search records by column value or row index range
- Display a specific column, the `order_id` column, or the first 11 rows
- Clean data by:
  - Removing rows with missing values
  - Replacing missing values
  - Removing duplicate rows
  - Standardising text to uppercase or lowercase
  - Removing columns
  - Removing extra whitespace
  - Viewing missing-value summaries
  - Converting column data types
  - Resetting the DataFrame index
- Generate:
  - Descriptive statistics
  - Mean, median, and mode
  - Range, variance, and standard deviation
  - Grouped statistics
  - Correlation matrices
- Export cleaned data as CSV or Excel
- Prevent accidental overwriting of an existing export file

## Technology Stack

- **Python 3**
- **pandas** for data loading, manipulation, analysis, and export
- **pytest** for automated unit tests

## Project Structure

```text
project/
|-- main.py            # Application entry point and main menu
|-- functions.py       # Data, cleaning, statistics, and export operations
|-- test_functions.py  # pytest test suite
|-- data.csv           # Example CSV dataset
|-- requirements.txt   # Python dependencies
`-- README.md          # Project documentation
```

## Requirements

- Python 3.9 or later recommended
- pandas
- pytest

For Excel export, pandas also requires a compatible Excel engine, such as `openpyxl`.

## Installation

Clone or download the project, open a terminal, and enter the project directory:

```bash
cd "C:\Users\Dell\Documents\python codes\project"
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
python -m pip install openpyxl
```

## Running the Application

Start the program from the project directory:

```bash
python main.py
```

The application presents a numbered menu:

```text
1. Import data
2. Show data
3. Filter data
4. Search data
5. Clean data
6. Perform statistical analysis
7. Data info
8. Download the new csv file
9. Exit
```

## Basic Usage

1. Choose **1** to import a CSV file.
2. Enter the CSV filename or its full path.
3. Use **2** to display the loaded DataFrame.
4. Use **3** or **4** to filter or search records.
5. Choose **5** to clean and transform the data.
6. Choose **6** to analyse numerical or grouped data.
7. Choose **8** to export the processed data.
8. Choose **9** to exit the application.

### Example

The included `data.csv` file can be used as a sample dataset:

```text
Enter a choice: 1
Eneter file name: data.csv
```

If the file is outside the project directory, enter its absolute path instead.

## Cleaning Data

The cleaning menu supports the following operations:

- Remove rows containing missing values in a chosen column
- Fill missing values in a chosen column
- Remove duplicate rows
- Convert a text column to uppercase or lowercase
- Remove a column
- Trim and normalise whitespace
- Display missing-value counts
- Convert a column to integer, float, string, or datetime
- Reset the row index

Importantly, cleaning operations take effect for the rest of the current application session. For persistent changes, export the cleaned DataFrame before exiting.

## Statistical Analysis

Available statistical operations include:

- **Descriptive statistics:** pandas summary information for a selected column
- **Central tendency:** mean, median, and mode
- **Dispersion:** range, variance, and standard deviation
- **Grouped statistics:** mean, median, standard deviation, and count
- **Correlation:** correlation matrix for numerical columns

Some analysis options require numerical columns or at least two numerical columns.

## Exporting Data

DataLens can save data in two locations:

1. The directory containing the original CSV file
2. A custom directory entered by the user

Supported formats are:

- CSV (`.csv`)
- Excel (`.xlsx`)

If the generated filename already exists, the application asks whether it should be overwritten.

## Running Tests

Run the test suite from the project directory:

```bash
python -m pytest -q
```

The tests cover search, filtering, column conversion, cleaning operations, index resetting, and CSV export behaviour.

## Current Limitations

- The interface is terminal-based and menu-driven.
- Search and filtering operations require exact column names.
- Excel export requires an Excel engine such as `openpyxl`.
- Data cleaning operations depend on the selected DataFrame column names and data types.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
