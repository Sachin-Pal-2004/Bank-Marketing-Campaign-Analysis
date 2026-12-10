# Predicting Bank Marketing Campaign Success Using Machine Learning

A data analytics project exploring customer and campaign factors associated with term-deposit subscriptions in a bank telemarketing dataset. The project uses Python for data understanding, cleaning and exploratory analysis, MySQL for structured querying, and Power BI for an interactive dashboard.

> **Dataset context:** This is historical data from direct marketing campaigns of a Portuguese banking institution (May 2008–November 2010). It should not be interpreted as data from an Indian bank or as evidence of current banking behaviour.

## Project objective

Explore the campaign data, identify patterns associated with a customer's subscription decision (`y`), and present useful findings through SQL analysis and an interactive Power BI dashboard. Add claims about a trained machine-learning model only when the model code and evaluation results are included in this repository.

## Tools and technologies

- **Python:** pandas, NumPy, Matplotlib, Seaborn, scikit-learn
- **SQL:** MySQL
- **Visualization:** Microsoft Power BI Desktop
- **Version control:** Git and GitHub

## Dataset

- **Source:** [UCI Machine Learning Repository – Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **File used:** `bank-additional-full.csv`
- **Original size:** 41,188 records; 20 input attributes and the target variable `y`
- **After duplicate removal:** 41,176 records (12 duplicate rows removed)
- **Target:** `y` — whether the client subscribed to a term deposit (`yes` / `no`)
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

### Dataset attribution

Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306

The dataset is provided under CC BY 4.0. Please retain this attribution when redistributing the dataset or derivative data.

## Repository structure

```text
Bank-Marketing-Campaign-Analysis/
├── DataSets/
│   ├── bank-additional-full.csv
│   └── bank_marketing_cleaned.csv
├── Python/
│   ├── 01_data_understanding.py
│   ├── 02_data_cleaning.py
│   └── 03_exploratory_data_analysis.py
├── SQL/
│   └── bank_marketing_analysis.sql
├── PowerBI/
│   └── Bank_Marketing_Analysis.pbix
├── Screenshots/
│   ├── Python/
│   ├── SQL/
│   └── Dashboard/
├── Documentation/
└── README.md
```

> Keep the actual folder and file names consistent with your local project. Remove any empty folders from this example, and add any additional model/report files that are genuinely part of the final project.

## Workflow

1. **Data understanding:** inspect the dataset shape, columns, data types, target distribution and data quality.
2. **Data cleaning:** identify and remove 12 duplicate records; retain the original source file unchanged and export a separate cleaned CSV.
3. **Exploratory data analysis:** examine subscription patterns by customer attributes, contact method, campaign history, month, day of week and call duration.
4. **SQL analysis:** use MySQL to validate records, calculate overall KPIs and compare subscription rates across customer and campaign segments.
5. **Power BI dashboard:** present headline KPIs and interactive breakdowns using charts and slicers.

## Headline figures from the cleaned data

| Metric | Value |
|---|---:|
| Total records | 41,176 |
| Subscribed (`yes`) | 4,639 |
| Not subscribed (`no`) | 36,537 |
| Overall subscription rate | 11.27% |

## Important analytical note

Call duration is known only after a call has taken place. It can be useful for retrospective analysis, but it should not be used as an input when claiming to predict subscription *before* the call. Any predictive model should document its feature-selection and evaluation approach and avoid this form of target leakage.

## Running the Python scripts

1. Install Python 3.
2. Create and activate a virtual environment.
3. Install the project dependencies (see `requirements.txt`).
4. Place the source CSV in `DataSets/`.
5. Run the scripts from the repository root in numerical order:

```bash
python Python/01_data_understanding.py
python Python/02_data_cleaning.py
python Python/03_exploratory_data_analysis.py
```

The scripts may expect the dataset path shown above. If your folder is named differently, update the file path in the scripts accordingly.

## MySQL

Create/use the `mca_bank_marketing` database, create the staging table, import the cleaned CSV, and run the analysis queries in `SQL/bank_marketing_analysis.sql`. Run database/table creation statements only when setting up a fresh database.

## Power BI

Open `PowerBI/Bank_Marketing_Analysis.pbix`. The report contains customer and campaign KPIs, subscription-rate charts, and interactive slicers. The MySQL connection may need to be configured for your own machine.

## Limitations

- The data describes one Portuguese bank's historical telemarketing campaign, not the Indian banking sector.
- The dataset is imbalanced: approximately 11.27% of the cleaned records are positive subscriptions.
- Associations in this dataset do not establish causation.
- Model performance should be reported only after a reproducible train/test evaluation has been completed and the model artifacts or code are included.

## Acknowledgements

Thanks to the UCI Machine Learning Repository and the dataset authors for making the Bank Marketing dataset available.
