# 🔍 Agentic AI Survey Data Analytics System

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.20+-red.svg)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **A comprehensive AI-powered system for ensuring reliability in survey data analytics through automated cleaning, intelligent analysis, and dynamic insight generation.**

## 🌟 Overview

The Agentic AI Survey Data Analytics System is a complete end-to-end solution that transforms raw survey data into actionable insights. It combines three powerful modules:

- **🧹 Intelligent Data Cleaning**: AI-powered duplicate detection, outlier identification, and data validation
- **📊 Advanced Analytics**: Statistical analysis, sentiment analysis, topic modeling, and semantic clustering  
- **💡 Dynamic Insights**: Automated insight generation with professional reporting and interactive dashboards

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- Windows 10/11 (tested) or Linux/macOS
- At least 4GB RAM (8GB recommended)
- Internet connection (for initial model downloads)

### Installation

1. **Clone/Download the project**:
   ```bash
   # Navigate to your project directory
   cd "Agentic AI System for Ensuring Reliability in Survey Data Analytics"
   ```

2. **Set up Python virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # Linux/macOS
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements_integrated.txt
   ```

4. **Download NLTK data** (required for text analysis):
   ```bash
   python -c "import nltk; nltk.download('punkt'); nltk.download('vader_lexicon'); nltk.download('stopwords')"
   ```

### 🎯 Launch Options

#### Option 1: Interactive Dashboard (Recommended)
```bash
python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
```
Then visit: **http://localhost:8503**

#### Option 2: Quick Command-Line Demo
```bash
python quick_integrated_run.py sample_survey_data.csv
```

#### Option 3: Full Integrated System
```bash
python integrated_survey_system.py --input-files your_data.csv --no-dashboard
```

#### Option 4: Interactive Launcher
```bash
python launcher.py
```

## 📁 Project Structure

```
Agentic AI Survey Analytics/
├── 🎯 Main Components
│   ├── integrated_survey_system.py    # Main orchestrator system
│   ├── dynamic_survey_dashboard.py    # Interactive web dashboard
│   ├── quick_integrated_run.py        # Quick demo without AI models
│   └── launcher.py                    # Interactive menu system
│
├── 🧹 Data Cleaning Module
│   └── agentic_ai_cleaner/
│       └── app/cleaner/
│           ├── survey_cleaner.py       # AI-powered data cleaning
│           ├── duplicate_detector.py   # Duplicate detection
│           └── outlier_detector.py     # Outlier identification
│
├── 📊 Analysis Module  
│   └── survey_analysis_output/         # Statistical analysis engine
│
├── 💡 Insights Module
│   └── Insight Generation/
│       ├── insight_generation.py      # AI insight generation
│       ├── dashboard.py               # Dashboard components
│       ├── report_generator.py        # PDF/HTML reports
│       └── visualization.py           # Chart generation
│
├── 🛠️ Utilities
│   ├── file_converter.py              # Multi-format file converter
│   ├── config.json                    # System configuration
│   └── test_integration.py            # Integration tests
│
├── 📋 Documentation
│   ├── README.md                      # This file
│   ├── HOW_TO_USE.md                  # Detailed usage guide
│   └── PROJECT_STATUS.md              # Development status
│
└── 📂 Sample Data
    ├── sample_survey_data.csv         # Sample dataset
    └── demo_survey_data.csv           # Demo dataset
```

## 💼 Features

### 🧹 **Intelligent Data Cleaning**
- **AI-Powered Duplicate Detection**: Uses sentence transformers for semantic similarity
- **Outlier Identification**: Statistical and ML-based outlier detection
- **Missing Data Handling**: Smart imputation and validation
- **Data Type Validation**: Automatic schema detection and correction
- **Quality Scoring**: Comprehensive data quality metrics

### 📊 **Advanced Analytics**
- **Statistical Analysis**: Descriptive statistics, distributions, correlations
- **Sentiment Analysis**: Text sentiment scoring using VADER and TextBlob
- **Topic Modeling**: Automatic topic extraction from text responses
- **Semantic Clustering**: Group similar responses using AI embeddings
- **Demographic Analysis**: Age groups, satisfaction breakdowns, category analysis

### 💡 **Dynamic Insight Generation**
- **Automated Insights**: AI-generated key findings and trends
- **Smart Recommendations**: Actionable recommendations based on data patterns
- **Professional Reports**: HTML and PDF report generation
- **Interactive Dashboards**: Real-time data exploration with Streamlit
- **Multi-Format Export**: CSV, JSON, Excel export capabilities

### 🎨 **Visualization Suite**
- **Interactive Charts**: Plotly-powered interactive visualizations
- **Statistical Plots**: Distribution plots, correlation matrices, trend analysis
- **Satisfaction Analysis**: Pie charts, rating distributions, category breakdowns
- **Custom Styling**: Professional color schemes and formatting

## 🎮 Usage Examples

### Processing Your Own Data

#### 1. Using the Dashboard (Easiest)
```bash
# Start the dashboard
python -m streamlit run dynamic_survey_dashboard.py --server.port=8503

# Visit http://localhost:8503
# Upload your CSV/JSON/Excel file
# View results instantly
```

#### 2. Command Line Processing
```bash
# Process a single file
python quick_integrated_run.py your_survey_data.csv

# Full pipeline with AI models
python integrated_survey_system.py --input-files data1.csv data2.csv

# Convert file formats first
python file_converter.py survey_data.json csv
```

#### 3. Programmatic Usage
```python
from integrated_survey_system import IntegratedSurveySystem

# Initialize system
system = IntegratedSurveySystem()

# Run complete pipeline
results = system.run_complete_pipeline(
    input_files=['survey_data.csv'],
    generate_dashboard=True
)

# Access results
print(f"Processed {results['total_responses']} responses")
print(f"Generated {len(results['insights'])} insights")
```

### 📋 **Supported File Formats**

| Format | Extensions | Encoding Support | Notes |
|--------|------------|------------------|-------|
| CSV | `.csv`, `.txt` | UTF-8, Latin-1, CP1252, ISO-8859-1 | Auto-detection |
| JSON | `.json` | UTF-8, Latin-1, CP1252, ISO-8859-1 | Nested objects supported |
| Excel | `.xlsx`, `.xls` | Native Excel encoding | All sheets |

### 📊 **Expected Data Structure**

Your survey data should include some of these columns (flexible):

```csv
response_id,age,gender,satisfaction,rating,feedback,category,timestamp
1,25,Female,Satisfied,4,"Great service",Support,2023-01-15
2,34,Male,Very Satisfied,5,"Excellent product",Product,2023-01-16
```

**Flexible Column Names**: The system automatically detects and maps common variations:
- `satisfaction` / `satisfaction_overall` / `overall_satisfaction`
- `rating` / `score` / `stars`
- `feedback` / `comments` / `text` / `response`
- `age` / `age_group` / `demographic_age`

## ⚙️ Configuration

### System Configuration (`config.json`)

```json
{
  "system": {
    "output_base_dir": "integrated_outputs",
    "log_level": "INFO",
    "max_memory_usage_gb": 4
  },
  "cleaning": {
    "similarity_threshold": 0.85,
    "duplicate_threshold": 0.98,
    "outlier_method": "iqr"
  },
  "analysis": {
    "enable_sentiment_analysis": true,
    "enable_topic_modeling": true,
    "n_topics": 5
  },
  "insights": {
    "output_formats": ["html", "pdf"],
    "dashboard_port": 8501,
    "visualization_dpi": 300
  }
}
```

### Environment Variables

```bash
# Optional: Set custom configuration
export SURVEY_CONFIG_PATH="/path/to/custom/config.json"

# Optional: Set output directory
export SURVEY_OUTPUT_DIR="/path/to/outputs"

# Optional: Disable GPU for transformers (if having issues)
export CUDA_VISIBLE_DEVICES=""
```

## 🔧 Troubleshooting

### Common Issues

#### 1. **Import Errors**
```bash
# Ensure virtual environment is activated
.venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements_integrated.txt --force-reinstall
```

#### 2. **Model Download Issues**
```bash
# Use the lightweight version (no model downloads)
python quick_integrated_run.py your_data.csv

# Or download models manually
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

#### 3. **Unicode/Encoding Errors**
```bash
# Convert your file first
python file_converter.py problematic_file.csv utf8_file.csv

# Or use the dashboard which auto-handles encoding
```

#### 4. **Port Already in Use**
```bash
# Try a different port
python -m streamlit run dynamic_survey_dashboard.py --server.port=8504
```

#### 5. **Memory Issues**
```bash
# Reduce memory usage in config.json
"max_memory_usage_gb": 2,
"chunk_size": 500
```

### Getting Help

1. **Check the logs**: Look in the `logs/` directory for detailed error messages
2. **Verify sample data**: Test with `sample_survey_data.csv` first
3. **Use quick mode**: Try `quick_integrated_run.py` to avoid model-related issues
4. **Check requirements**: Ensure all dependencies are installed correctly

## 📈 Performance Tips

### For Large Datasets (>10,000 rows)
```json
{
  "performance": {
    "parallel_processing": true,
    "max_workers": 8,
    "chunk_size": 2000,
    "memory_optimization": true
  }
}
```

### For Resource-Constrained Systems
```bash
# Use the lightweight quick run
python quick_integrated_run.py your_data.csv

# Or disable AI features
python integrated_survey_system.py --input-files data.csv --no-ai-models
```

## 🤝 Contributing

### Development Setup
```bash
# Install development dependencies
pip install pytest pytest-cov black flake8

# Run tests
python -m pytest test_integration.py -v

# Format code
black *.py

# Lint code
flake8 *.py --max-line-length=100
```

### Adding New Features
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Add your changes with tests
4. Run the test suite: `python -m pytest`
5. Submit a pull request

## 📊 Example Output

### Generated Files
```
outputs/
├── cleaned_data_20231027_143022.csv        # Cleaned dataset
├── analysis_results_20231027_143022.json   # Raw analysis data
├── integrated_report_20231027_143022.html  # Professional report
├── survey_insights_dashboard/               # Interactive dashboard
└── visualizations/                         # Generated charts
    ├── satisfaction_distribution.png
    ├── rating_trends.png
    └── demographic_analysis.png
```

### Sample Report Sections
- 📋 **Executive Summary**: Key metrics and overview
- 🧹 **Data Quality Assessment**: Cleaning results and data health
- 📊 **Statistical Analysis**: Distributions, correlations, trends  
- 💭 **Sentiment Analysis**: Text feedback sentiment scoring
- 🏷️ **Topic Analysis**: Automatic theme extraction
- 🎯 **Key Insights**: AI-generated findings
- 📈 **Recommendations**: Actionable next steps

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏆 Acknowledgments

- **Sentence Transformers**: For semantic similarity and embeddings
- **Streamlit**: For the interactive dashboard framework
- **Plotly**: For interactive visualizations
- **Pandas & NumPy**: For data processing capabilities
- **NLTK & TextBlob**: For natural language processing
- **ReportLab**: For PDF report generation

## 📞 Support

For support, questions, or feature requests:

1. **Documentation**: Check `HOW_TO_USE.md` for detailed instructions
2. **Issues**: Create an issue with detailed error messages and steps to reproduce
3. **Discussions**: Use for general questions and feature suggestions

---

**🎉 Ready to transform your survey data into actionable insights? Get started with the interactive dashboard!**

```bash
python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
```

Visit **http://localhost:8503** and upload your first survey dataset! 🚀