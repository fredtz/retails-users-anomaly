 ✧･ﾟ: *✧･ﾟ:*        *:･ﾟ✧*:･ﾟ✧
          ╭──────────────╮
          │  𝐁𝐥𝐚𝐜𝐤𝐒𝐰𝐚𝐧   │
          ╰──────────────╯
      ✧･ﾟ: *✧･ﾟ:*        *:･ﾟ✧*:･ﾟ✧

# BlackSwan Project

An end-to-end pipeline and Streamlit app to validate and detect anomalies in user sales datasets.

## Description

BlackSwan is a data quality monitoring system for retail user sales data. It performs comprehensive validation, drift detection, and anomaly identification to ensure data integrity and flag potential issues.

### Key Features
- **Data Validation**: Uses Pandera for schema validation including data types, ranges, regex patterns, and custom checks.
- **Drift Detection**: Implements Population Stability Index (PSI) to monitor distribution changes in numeric and categorical features, plus volume drift checks.
- **Anomaly Detection**: Employs Isolation Forest algorithm to identify outlier records based on user profiles.
- **Interactive Dashboard**: Streamlit-based web app for uploading data, running analysis, and visualizing results.

### Libraries and Algorithms
- **Pandas & Numpy**: Data manipulation and numerical operations.
- **Scikit-learn**: Isolation Forest for anomaly detection, RobustScaler for feature preprocessing.
- **Pandera**: Data validation and schema enforcement.
- **PyArrow**: Efficient data format handling.
- **Streamlit**: Web application framework for the dashboard.
- **PyYAML**: Configuration file parsing.

## Structure
```
retail-users-anomaly/
├─ app/
│  ├─ streamlit_app.py
│  ├─ config.yaml
│  └─ pipeline/
│      ├─ __init__.py
│      ├─ config.py
│      ├─ data_validation.py
│      ├─ drift.py
│      ├─ anomalies.py
│      ├─ io_utils.py
│      └─ run_pipeline.py
├─ data/
│  ├─ users_sales_clean.csv
│  └─ users_sales_messed.csv
├─ outputs/
├─ requirements.txt
├─ Dockerfile
└─ docker-compose.yml
```

## Run (Docker)
```bash
docker compose up --build
# open http://localhost:8501
```

## Run (CLI)
```bash
docker run --rm -v ${PWD}/data:/app/data -v ${PWD}/outputs:/app/outputs users-anomaly \
  python -m app.pipeline.run_pipeline
```
