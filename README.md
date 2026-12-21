# FinGrievance Intelligence

**Machine Learning for Consumer Complaint Analysis, Relief Outcome Prediction, and Exploratory Root-Cause Theme Discovery**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Notebook-Jupyter-orange.svg)](https://jupyter.org/)
[![Status](https://img.shields.io/badge/Project-Research%20%26%20Development-informational.svg)]()

FinGrievance Intelligence is an end-to-end data analytics and machine learning project built using the **Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database**. It explores consumer financial complaints, prepares the data for analysis, predicts whether a complaint receives monetary or non-monetary relief, and groups similar issue/sub-issue labels into exploratory themes.

> **Implementation note:** The current notebook uses structured complaint fields, including `Issue` and `Sub-issue`. It does **not** use free-text consumer complaint narratives. The discovered themes are therefore exploratory groupings of CFPB issue labels, not verified real-world root causes.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Objectives](#objectives)
- [Dataset](#dataset)
- [Technology Stack](#technology-stack)
- [Implemented Workflow](#implemented-workflow)
- [Data Preparation and Exploratory Analysis](#data-preparation-and-exploratory-analysis)
- [Machine Learning Approach](#machine-learning-approach)
- [Model Evaluation](#model-evaluation)
- [Exploratory Theme Discovery](#exploratory-theme-discovery)
- [Explainability](#explainability)
- [How to Run](#how-to-run)
- [Repository Structure](#repository-structure)
- [Limitations and Considerations](#limitations-and-considerations)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## Project Overview

Consumer financial complaint records contain information about financial products, reported issues, companies, submission channels, locations, and company responses. Analyzing these records can help identify complaint patterns and understand how response outcomes vary across complaint characteristics.

This project implements a reproducible workflow covering:

1. Data loading, validation, and cleaning.
2. Exploratory data analysis (EDA) and visualization.
3. Creation of a binary relief outcome target.
4. Training and evaluation of multiple classification models.
5. Model selection using cross-validated Precision-Recall AUC (PR-AUC).
6. SHAP-based model interpretation.
7. TF-IDF and K-Means analysis of issue/sub-issue labels.
8. Prediction for a new complaint using the trained models.

The notebook currently analyzes the broader consumer financial complaints dataset across multiple financial products; it is not restricted to credit-card complaints.

## Problem Statement

Financial institutions receive complaints about products and services such as debt collection, credit cards, checking and savings accounts, mortgages, and loans. Complaint categories provide a useful classification, but they do not by themselves explain patterns in company response outcomes.

The project addresses the following analytical questions:

- Which financial products and complaint issues account for the largest complaint volumes?
- How do complaint characteristics relate to whether a company response includes relief?
- Can structured complaint attributes be used to estimate the probability of a relief outcome?
- Can similar issue and sub-issue labels be grouped into broader exploratory themes?

The model identifies statistical patterns in historical records. It does not establish that a company or complaint characteristic causes a particular outcome.

## Objectives

- Acquire and inspect consumer financial complaint data.
- Validate complaint identifiers and assess data quality.
- Handle missing values and standardize text, dates, and column names.
- Perform descriptive analysis and create visualizations.
- Engineer date-based features for modelling.
- Define a binary target for relief versus no relief.
- Train and compare classification algorithms.
- Evaluate performance with metrics suitable for an imbalanced target.
- Explain model predictions using SHAP.
- Explore issue/sub-issue groupings using TF-IDF and K-Means.
- Demonstrate predictions for a new complaint record.

## Dataset

| Attribute | Description |
|---|---|
| Dataset | CFPB Consumer Complaint Database |
| Publisher | Consumer Financial Protection Bureau (CFPB) |
| Source | [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/) |
| Download | [Download complaint data (CSV ZIP)](https://files.consumerfinance.gov/ccdb/complaints.csv.zip) |
| Format used | CSV |
| Records loaded in the notebook | 47,053 |
| Original columns | 15 |
| Records used for classification | 39,925 |
| Modelling features | 11 |

The notebook was run using a local CSV file. The 47,053-record count describes the dataset snapshot used in that run; the CFPB publishes updated data, so a newly downloaded dataset may produce different counts and results.

### Target Variable

The notebook creates `relief_flag` from `Company response to consumer`:

| Company response category | Target |
|---|---:|
| Closed with monetary relief | 1 — Relief |
| Closed with non-monetary relief | 1 — Relief |
| Closed with explanation | 0 — No Relief |

Records marked `In progress` and `Untimely response` are excluded from the classification dataset. The notebook maps the response categories explicitly rather than relying on partial text matching.

### Target Distribution

Of the 39,925 records used for modelling:

| Class | Records | Share |
|---|---:|---:|
| No Relief | 30,599 | 76.64% |
| Relief | 9,326 | 23.36% |

Because the target classes are imbalanced, accuracy is not used as the only measure of model quality.

## Technology Stack

### Language and development environment

- Python
- Jupyter Notebook

### Data analysis and visualization

- NumPy
- Pandas
- Matplotlib
- Seaborn

### Machine learning and preprocessing

- Scikit-learn
- XGBoost
- Joblib

### Model explainability

- SHAP

### Text analysis

- Scikit-learn TF-IDF Vectorizer
- K-Means clustering

The notebook contains an optional XGBoost dependency check. Install XGBoost if you want to run that model section.

## Implemented Workflow

```text
Dataset Acquisition
        |
        v
Data Loading and Inspection
        |
        v
Data Quality Assessment
        |
        v
Data Cleaning and Preprocessing
        |
        v
Exploratory Data Analysis
        |
        v
Feature Engineering
        |
        v
Target Variable Construction
        |
        v
Stratified Train-Test Split
        |
        v
Class Imbalance Handling
        |
        v
Model Training and Cross-Validation
        |
        v
Model Evaluation and Comparison
        |
        +----------------------+
        |                      |
        v                      v
SHAP Explainability     TF-IDF and K-Means
        |                      |
        +----------+-----------+
                   |
                   v
        New Complaint Prediction
                   |
                   v
          Save Model and Results
```

## Data Preparation and Exploratory Analysis

The notebook performs the following data preparation tasks:

- Loads the complaint CSV and inspects its dimensions, columns, data types, and descriptive statistics.
- Checks missing values and duplicate records.
- Standardizes column names to lowercase `snake_case`.
- Converts complaint date fields to datetime values.
- Cleans text fields and standardizes state values.
- Validates complaint IDs.
- Handles missing values in fields such as `sub_issue`, `company_public_response`, `state`, `zip_code`, and `tags`.
- Engineers `response_days` for exploratory response-time analysis.
- Performs a final data-quality check.

### Data Quality Results

| Check | Result |
|---|---:|
| Records after cleaning | 47,053 |
| Columns after feature engineering | 16 |
| Duplicate rows | 0 |
| Duplicate complaint IDs | 0 |
| Missing values after treatment | 0 |
| Negative response-day values | 0 |

### EDA Areas

The notebook explores and visualizes:

- Complaint volume by financial product.
- Most frequently reported issues and sub-issues.
- Complaint volume by company and state.
- Submission channels.
- Company response categories by product.
- Timely versus untimely responses.
- Response-time patterns.
- Complaint volume trends over time.
- Missing-value distribution.

## Machine Learning Approach

### Features

The model uses 11 features available from the complaint record:

**Categorical features**
- `product`
- `sub_product`
- `issue`
- `sub_issue`
- `company`
- `state`
- `tags`
- `submitted_via`

**Numerical features**
- `year`
- `month`
- `weekday_num`

### Leakage Prevention and Data Splitting

The notebook excludes fields that would reveal the outcome or would not be available when a complaint is submitted. These include the company response, company public response, timely-response indicator, complaint ID, and `response_days`.

The data is divided using a **stratified random 80:20 train-test split**:

| Split | Records |
|---|---:|
| Training | 31,940 |
| Testing | 7,985 |
| Total | 39,925 |

A fixed random state is used for reproducibility. Rare categorical values are grouped using category frequencies learned from the training data.

> **Evaluation note:** This is a stratified random split, not a chronological or time-based split. The reported test metrics should not be described as time-based validation.

### Class Imbalance

The Relief class represents 23.36% of the modelling data. The notebook uses class-weighting strategies and imbalance-aware evaluation metrics to reduce reliance on accuracy alone.

### Algorithms

Four classification models are trained and compared:

| Model | Purpose |
|---|---|
| Logistic Regression | Interpretable linear classification baseline |
| Random Forest | Ensemble of decision trees for non-linear patterns |
| HistGradientBoosting | Gradient-boosted tree model |
| XGBoost | Gradient-boosting implementation |

### Model Selection

The final model is selected using **5-fold cross-validated PR-AUC on the training data**. The test set is reserved for final performance reporting. PR-AUC is emphasized because the Relief class is the minority class.

## Model Evaluation

The following results are from the notebook run represented in this repository.

### Test Set Performance

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7760 | 0.5141 | 0.7405 | 0.6069 | 0.8504 | 0.6960 |
| Random Forest | **0.7956** | **0.5472** | 0.7244 | **0.6234** | 0.8555 | 0.7090 |
| HistGradientBoosting | 0.7821 | 0.5230 | **0.7619** | 0.6203 | **0.8576** | 0.7113 |
| XGBoost | 0.7877 | 0.5329 | 0.7373 | 0.6187 | 0.8570 | 0.7105 |

### Selected Model: XGBoost

XGBoost was selected because it achieved the highest **5-fold cross-validated PR-AUC on the training set (0.6995)** among the evaluated models.

Its held-out test results were:

| Metric | Score |
|---|---:|
| Test Accuracy | 0.7877 |
| Precision | 0.5329 |
| Recall | 0.7373 |
| F1-Score | 0.6187 |
| ROC-AUC | 0.8570 |
| PR-AUC | 0.7105 |

**Interpretation:** The selected model provides a useful baseline for estimating relief probability from structured complaint attributes. Random Forest achieved the highest test accuracy and F1-score, while HistGradientBoosting achieved the highest test recall, ROC-AUC, and PR-AUC. XGBoost was selected based on the separate cross-validation criterion, not because it led every test metric.

The notebook also generates classification reports, confusion matrices, ROC curves, Precision-Recall curves, and metric comparison plots.

## Exploratory Theme Discovery

The notebook applies TF-IDF and K-Means to the combined `Issue` and `Sub-issue` labels.

Process:

1. Groups records by unique Issue/Sub-issue combinations.
2. Calculates complaint counts and relief rates for each combination.
3. Converts the combined labels into TF-IDF vectors using unigrams and bigrams.
4. Evaluates candidate cluster counts using silhouette scores.
5. Fits K-Means with complaint counts as sample weights.
6. Summarizes the resulting exploratory themes.

### Theme Discovery Results

The notebook identified 3 clusters from 252 unique Issue/Sub-issue combinations.

| Exploratory theme | Complaints | Relief rate |
|---|---:|---:|
| account / problem / managing | 26,184 | 19.57% |
| debt / owed debt / debt owed | 9,069 | 33.33% |
| threatened / credit damaged / damaged | 4,672 | 25.21% |

These labels are generated from the top TF-IDF terms in each cluster. They are descriptive cluster labels, not manually verified root causes. Since the source dataset does not provide free-text narratives in this notebook workflow, this analysis should be interpreted as exploratory grouping of structured issue labels.

## Explainability

SHAP is used to examine how input features contribute to the model's predicted relief probabilities. The notebook reports the company feature as the top feature by the summarized SHAP impact in its run.

SHAP describes model behaviour and feature associations. It does not prove that a feature causes a relief outcome or explain the actual circumstances behind an individual complaint.

## How to Run

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd FinGrievance-Intelligence
```

Replace the placeholder with the actual GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install numpy pandas matplotlib seaborn scikit-learn jupyter joblib shap xgboost
```

### 4. Download the dataset

Download the CFPB complaint dataset from the [official CSV ZIP link](https://files.consumerfinance.gov/ccdb/complaints.csv.zip), extract it, and place the CSV in the project's dataset directory.

### 5. Update the dataset path

The uploaded notebook currently contains a machine-specific Windows file path. Update the `pd.read_csv(...)` path in the data-loading cell to point to the CSV location on your computer.

For example:

```python
data = pd.read_csv(
    "Dataset/Consumer Financial Complaints.csv",
    dtype={"ZIP code": str}
)
```

Make sure the filename matches the CSV you downloaded.

### 6. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the notebooks in the `notebooks/` directory and run the cells in sequence, starting with `01_Data_Understanding.ipynb`. The consolidated notebook is `07_Consumer_Financial_Complaints.ipynb`.

The project also contains a modular Python implementation under `src/` and a `main.py` entry point. Run `python main.py` only after confirming that the script's configured dataset and output paths match your local folder structure.

> Output locations depend on the paths configured in the scripts and notebooks. Keep generated files in the appropriate `results/` or `Model_Outputs/` directory.

## Repository Structure

The repository is organized into separate notebooks for each stage of the machine learning workflow, reusable Python modules, execution scripts, datasets, visualizations, and generated outputs.

```text
FinGrievance-Intelligence/
│
├── dataset/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_Feature_Engineering.ipynb
│   ├── 05_Model_Training.ipynb
│   ├── 06_Model_Evaluation.ipynb
│   └── 07_Consumer_Financial_Complaints.ipynb
│
├── visualizations/
│
├── results/
│   └── predictions/
│
├── Model_Outputs/
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   └── model_evaluation.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Directory and File Descriptions

| Path | Purpose |
|---|---|
| `dataset/raw/` | Original downloaded CFPB dataset |
| `dataset/cleaned/` | Cleaned and processed dataset files |
| `notebooks/` | Seven notebooks covering the project workflow |
| `visualizations/` | Exported EDA charts, model plots, and other figures |
| `results/predictions/` | Prediction outputs and related result files |
| `Model_Outputs/` | Trained model artifacts, evaluation summaries, and generated analysis files |
| `src/data_preprocessing.py` | Reusable data cleaning and preprocessing functions |
| `src/feature_engineering.py` | Feature creation and transformation functions |
| `src/model_training.py` | Model training and selection logic |
| `src/model_evaluation.py` | Model evaluation and comparison functions |
| `main.py` | Main entry point for running the Python workflow |
| `requirements.txt` | Python package dependencies |
| `.gitignore` | Files and folders excluded from version control |

**Notebook sequence:** The six numbered stage notebooks document data understanding, preprocessing, EDA, feature engineering, model training, and model evaluation. The consolidated `07_Consumer_Financial_Complaints.ipynb` notebook brings the project workflow together.

**Note:** Keep the folder and file names in this section synchronized with the actual GitHub repository. Include only output files that are generated by your implementation. Do not commit virtual environments, credentials, private data, or unnecessarily large raw datasets. If the raw dataset is not committed, retain the official download instructions in the Dataset section.

## Limitations and Considerations

- The current workflow uses structured CFPB complaint fields; it does not process free-text complaint narratives.
- TF-IDF and K-Means group Issue/Sub-issue labels into exploratory themes. The clusters are not verified causal explanations.
- The train-test split is stratified and random, not time-based. Performance on future complaint periods may differ.
- The target represents the recorded company response category, not a complete measure of consumer satisfaction or whether the underlying issue was resolved fairly.
- The dataset is imbalanced, and model precision/recall should be considered alongside accuracy.
- SHAP values describe model associations, not causality.
- Results may change when the CFPB dataset is refreshed or the notebook is rerun with different data or library versions.
- A predicted probability is a model estimate, not a guarantee of the outcome of a real complaint.

## Future Enhancements

- Restrict analysis to a clearly defined product segment, such as credit-card complaints, when required by the use case.
- Incorporate and analyze complaint narratives where available and permitted.
- Evaluate chronological train-validation-test splits to measure performance on later complaints.
- Improve theme discovery and validate clusters with domain knowledge.
- Tune classification thresholds based on the operational cost of false positives and false negatives.
- Add calibration analysis and more robust model monitoring.
- Develop a dashboard for company, product, issue, trend, and model insights.
- Investigate a carefully defined company-level outcome comparison, with suitable controls and uncertainty estimates.
- Package the prediction workflow into a reusable application or API.

## Author

**Sivasuriyan Velmurugan**

- **Organization:** Anudip Foundation
- **Program:** Artificial Intelligence and Machine Learning (AIML)
- **Batch Code:** ANPD7444

---

If you find this project useful, consider giving the repository a ⭐ on GitHub.
