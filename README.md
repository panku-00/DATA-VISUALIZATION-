# 📊 AI Data Visualizer

An intelligent **Streamlit-based Data Visualization and Analysis Tool** that allows users to upload **any dataset** (CSV, Excel, etc.)—including datasets downloaded from Kaggle—and instantly perform data exploration, cleaning, visualization, and statistical analysis without writing code.

---

## 🚀 Features

### 📂 Upload Any Dataset
- Upload CSV files
- Upload Excel (.xlsx) files
- Supports datasets from Kaggle and other sources
- Handles large datasets efficiently

---

### 🔍 Automatic Data Analysis

The application automatically performs:

- Dataset Overview
- Shape of Dataset
- Number of Rows & Columns
- Data Types
- Missing Values Detection
- Duplicate Rows Detection
- Unique Value Count
- Statistical Summary
- Memory Usage
- Column Information

---

### 🧹 Data Cleaning

- Remove Duplicate Rows
- Handle Missing Values
- Drop Columns
- Rename Columns
- Convert Data Types
- Fill Null Values
- Remove Outliers (Optional)

---

### 📈 Interactive Visualizations

Generate beautiful interactive charts using Plotly.

Available charts include:

- Bar Chart
- Line Chart
- Scatter Plot
- Histogram
- Pie Chart
- Box Plot
- Area Chart
- Violin Plot
- Heatmap
- Correlation Matrix
- Pair Plot
- Count Plot
- Density Plot

---

### 📊 Statistical Analysis

- Mean
- Median
- Mode
- Standard Deviation
- Variance
- Correlation
- Covariance
- Percentiles
- Distribution Analysis
- Skewness
- Kurtosis

---

### 📉 Correlation Analysis

- Correlation Heatmap
- Positive Correlation Detection
- Negative Correlation Detection
- Highly Correlated Features

---

### 🎯 Machine Learning Ready

Automatically identifies:

- Numerical Columns
- Categorical Columns
- Target Variable Suggestions
- Feature Selection
- Dataset Quality Report

---

### 📥 Export Options

- Download Cleaned Dataset
- Download Charts
- Export Analysis Report
- Export CSV

---

## 🛠️ Tech Stack

| Technology | Usage |
|------------|-------|
| Python | Backend |
| Streamlit | Web Application |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Plotly | Interactive Graphs |
| Matplotlib | Visualization |
| Seaborn | Statistical Charts |
| OpenPyXL | Excel Support |

---

## 📁 Project Structure

```
AI-Data-Visualizer/
│
├── app.py
├── requirements.txt
├── README.md
├── assets/
│
├── pages/
│   ├── Home.py
│   ├── Dataset.py
│   ├── Visualization.py
│   ├── Statistics.py
│   └── Export.py
│
├── utils/
│   ├── data_loader.py
│   ├── cleaning.py
│   ├── visualization.py
│   ├── analysis.py
│   └── helper.py
│
└── datasets/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI-Data-Visualizer.git
```

Move into the project

```bash
cd AI-Data-Visualizer
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📦 Requirements

```
streamlit
pandas
numpy
plotly
matplotlib
seaborn
openpyxl
scikit-learn
```

Install using

```bash
pip install -r requirements.txt
```

---

## 📊 Supported Dataset Formats

- CSV
- XLSX
- XLS
- Kaggle Datasets
- Custom Datasets

---

## 🧠 How It Works

1. Launch the Streamlit application.
2. Upload a dataset (CSV or Excel).
3. The application automatically loads and analyzes the data.
4. Explore dataset statistics, missing values, duplicates, and column information.
5. Generate interactive visualizations with customizable chart options.
6. Clean and transform the dataset if needed.
7. Download the cleaned dataset and analysis results.

---

## 🎯 Use Cases

- Data Science Projects
- Machine Learning Preprocessing
- Kaggle Competitions
- Exploratory Data Analysis (EDA)
- College Projects
- Research Analysis
- Business Intelligence
- Data Visualization Learning

---

## 📸 Screenshots

> Add screenshots of your application here.

Example:

```
Home Page
Upload Dataset
Dashboard
Charts
Statistics
Correlation Heatmap
```

---

## 🔮 Future Enhancements

- AI-powered data insights
- Automatic chart recommendations
- Natural language querying
- Predictive analytics
- Machine learning model training
- PDF report generation
- Dashboard sharing
- SQL database connectivity
- Real-time data visualization
- Cloud deployment support

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

PANKAJ KUMAR 

B.Tech Computer Science (AI & DS)

Passionate about:
- Artificial Intelligence
- Data Visualization
- Full-Stack Development

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub!
