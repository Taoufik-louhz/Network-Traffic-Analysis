# Network Traffic Analysis Using UNSW-NB15

## Project Overview

This individual Data Analysis project investigates network traffic patterns and cybersecurity attacks using the UNSW-NB15 dataset.

The project combines exploratory data analysis, data preprocessing, statistical modelling, and an interactive dashboard.

## Dataset

- Dataset: UNSW-NB15 Training Set
- Records: 175,341
- Columns: 45
- Normal traffic: 56,000 records
- Attack traffic: 119,341 records

### Dataset Source

The dataset is publicly available from the official University of New South Wales (UNSW) website:

https://research.unsw.edu.au/projects/unsw-nb15-dataset

This project uses the `UNSW_NB15_training-set.csv` file containing 175,341 network traffic records.

The dataset is not included in this GitHub repository due to its size.

To reproduce the project, download the training dataset and place it in the `data/` directory with the filename `UNSW_NB15_training-set.csv`.

Dataset reference:
Moustafa, N., & Slay, J. (2015). UNSW-NB15: A comprehensive data set for network intrusion detection systems. MilCIS, IEEE.

## Project Objectives

1. Explore normal and malicious network traffic.
2. Identify the most frequent attack categories and protocols.
3. Analyse connection duration, packets, and transferred bytes.
4. Develop classification models to distinguish normal traffic from attacks.
5. Present the findings through an interactive dashboard.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit and Plotly
- Jupyter Notebook

## Machine Learning Results

Two classification models were evaluated using an 80/20 train-test split.

| Model | Test Accuracy |
|---|---|
| Logistic Regression | 77.33% |
| Random Forest | 93.97% |

Random Forest achieved the highest test accuracy among the two evaluated models.

These results describe performance on the selected dataset and do not guarantee equivalent performance on real-world network traffic.

## Project Structure

- `data/` - Original and cleaned datasets
- `src/data_pipeline.py` - Data loading, validation, and cleaning
- `reports/` - Exported analysis and model evaluation results
- `Network_Traffic_Analysis.ipynb` - Exploratory analysis and machine learning
- `dashboard.py` - Interactive Streamlit dashboard
- `requirements.txt` - Required Python libraries

## How to Run the Project

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Prepare the Dataset

Place `UNSW_NB15_training-set.csv` inside the `data/` folder.

Run the data pipeline:

```bash
python src/data_pipeline.py
```

This generates `data/UNSW_NB15_cleaned.csv`.

### 3. Run the Analysis

Open `Network_Traffic_Analysis.ipynb` in Jupyter Notebook.

Select **Restart & Run All** to reproduce the analysis and generate the model result files in `reports/`.

### 4. Launch the Dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local address displayed in the terminal.

## Dashboard Features

- Network traffic statistics
- Normal versus attack distribution
- Attack category analysis
- Protocol distribution
- Interactive traffic duration analysis
- Packet and data volume comparisons
- Machine learning model comparison
- Random Forest confusion matrix
- Feature importance visualization

## Limitations

The analysis uses the UNSW-NB15 training dataset. Model performance should be further validated on independent data before considering real-world deployment.
