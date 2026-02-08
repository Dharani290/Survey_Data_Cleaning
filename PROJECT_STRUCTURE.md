# 📁 Project Structure Guide

## 🏗️ High-Level Architecture

```
Agentic AI Survey Analytics System
│
├── 🎯 User Interface Layer
│   ├── Interactive Dashboard (Streamlit)
│   ├── Command Line Interface
│   └── Interactive Launcher
│
├── 🔧 Processing Engine
│   ├── Data Cleaning Module (AI-Powered)
│   ├── Statistical Analysis Engine
│   └── Insight Generation System
│
├── 📊 Output Generation
│   ├── Professional Reports (HTML/PDF)
│   ├── Interactive Visualizations
│   └── Data Export (CSV/JSON/Excel)
│
└── ⚙️ System Infrastructure
    ├── Configuration Management
    ├── Error Handling & Logging
    └── File Format Conversion
```

## 📂 Detailed Directory Structure

```
Agentic AI System for Ensuring Reliability in Survey Data Analytics/
│
├── 🎯 MAIN ENTRY POINTS
│   ├── dynamic_survey_dashboard.py    # 🌟 Primary Dashboard (RECOMMENDED)
│   ├── integrated_survey_system.py    # Full AI-powered system
│   ├── quick_integrated_run.py        # Fast demo without AI models
│   ├── launcher.py                    # Interactive menu system
│   └── file_converter.py              # Multi-format file converter
│
├── 🧹 DATA CLEANING MODULE
│   └── agentic_ai_cleaner/
│       ├── __MACOSX/                  # macOS metadata (can ignore)
│       └── agentic_ai_cleaner/
│           ├── requirements.txt        # Cleaning module dependencies
│           ├── run_cleaning.py         # Standalone cleaning script
│           └── app/
│               ├── cleaner/
│               │   ├── survey_cleaner.py      # 🤖 AI-powered data cleaning
│               │   ├── duplicate_detector.py  # Duplicate identification
│               │   ├── outlier_detector.py    # Outlier detection
│               │   ├── data_validator.py      # Data validation
│               │   └── quality_scorer.py      # Data quality metrics
│               ├── data/               # Sample cleaning data
│               └── logs/               # Cleaning operation logs
│
├── 📊 ANALYSIS MODULE
│   └── survey_analysis_output/         # Statistical analysis engine
│       ├── analysis_engine.py          # Core analysis algorithms
│       ├── sentiment_analyzer.py       # Text sentiment analysis
│       ├── topic_extractor.py          # Topic modeling
│       └── statistical_processor.py    # Statistical computations
│
├── 💡 INSIGHTS & VISUALIZATION MODULE
│   └── Insight Generation/
│       ├── insight_generation/
│       │   ├── __init__.py
│       │   ├── config.py               # Insights configuration
│       │   ├── insight_generation.py   # 🧠 AI insight generator
│       │   ├── report_generator.py     # PDF/HTML report creation
│       │   ├── visualization.py        # Chart and graph generation
│       │   ├── dashboard.py            # Dashboard components
│       │   └── example_usage.py        # Usage examples
│       │   └── utils/                  # Utility functions
│       ├── survey_dashboard_app.py     # Legacy dashboard
│       ├── run_individual_components.py # Component testing
│       ├── dashboard_data.json         # Sample dashboard data
│       ├── logs/                       # Insight generation logs
│       ├── outputs/                    # Generated outputs
│       ├── reports/                    # Generated reports
│       └── visualizations/             # Generated charts
│
├── 🛠️ UTILITIES & HELPERS
│   ├── config.json                     # 🔧 System configuration
│   ├── test_integration.py             # Integration tests
│   ├── start_dashboard.bat             # Windows launcher script
│   ├── start_dashboard.ps1             # PowerShell launcher script
│   └── requirements_integrated.txt     # 📦 All dependencies
│
├── 📋 DOCUMENTATION
│   ├── README.md                       # 📖 Main documentation (this file)
│   ├── HOW_TO_USE.md                   # Detailed usage guide
│   ├── PROJECT_STATUS.md               # Development status
│   ├── CHANGELOG.md                    # Version history
│   └── LICENSE                         # MIT license
│
├── 📂 SAMPLE DATA
│   ├── sample_survey_data.csv          # Sample dataset for testing
│   ├── demo_survey_data.csv            # Demo dataset
│   └── dashboard_data.json             # Sample dashboard data
│
├── 📈 OUTPUTS (Generated at Runtime)
│   ├── integrated_outputs/             # Main output directory
│   ├── cleaned_data_*.csv              # Cleaned datasets
│   ├── analysis_results_*.json         # Analysis results
│   ├── integrated_report_*.html        # Professional reports
│   ├── simple_demo_visualizations/     # Demo charts
│   ├── reports/                        # Generated reports
│   ├── visualizations/                 # Generated charts
│   └── logs/                           # System logs
│
├── 🐍 PYTHON ENVIRONMENT
│   ├── .venv/                          # Virtual environment
│   └── __pycache__/                    # Python cache files
│
└── 🧪 DEVELOPMENT & TESTING
    ├── example_usage.py                # Usage examples
    ├── simple_demo.py                  # Simple demonstration
    ├── quick_demo.py                   # Quick demo script
    └── run_modules.py                  # Module runner
```

## 🎯 Key Files Explained

### 🌟 Primary Entry Points

| File | Purpose | When to Use |
|------|---------|-------------|
| `dynamic_survey_dashboard.py` | **Main Dashboard** | 🥇 **RECOMMENDED** - Upload files, get instant insights |
| `integrated_survey_system.py` | Full AI System | Complex analysis with AI models |
| `quick_integrated_run.py` | Fast Demo | Quick testing without model downloads |
| `launcher.py` | Interactive Menu | Explore different features |

### 🔧 Core Modules

| Module | Location | Functionality |
|--------|----------|---------------|
| **Data Cleaning** | `agentic_ai_cleaner/` | AI duplicate detection, outlier removal, validation |
| **Analysis Engine** | `survey_analysis_output/` | Statistical analysis, sentiment, topics |
| **Insight Generation** | `Insight Generation/` | AI insights, reports, visualizations |

### 📊 Configuration & Setup

| File | Purpose |
|------|---------|
| `config.json` | System settings, thresholds, output formats |
| `requirements_integrated.txt` | All Python dependencies |
| `.venv/` | Isolated Python environment |

## 🚀 Execution Flow

### Standard Pipeline
```
Input Data (CSV/JSON/Excel)
    ↓
📂 File Format Detection & Loading
    ↓
🧹 AI-Powered Data Cleaning
    ↓
📊 Statistical & Sentiment Analysis
    ↓
💡 AI Insight Generation
    ↓
📄 Professional Report Creation
    ↓
🌐 Interactive Dashboard Display
```

### Quick Demo Pipeline
```
Sample Data
    ↓
🧹 Basic Data Cleaning (No AI)
    ↓
📊 Statistical Analysis
    ↓
💡 Rule-Based Insights
    ↓
📄 HTML Report Generation
```

## 🎮 How to Navigate

### For New Users
1. **Start Here**: `README.md` (this file)
2. **Quick Start**: Run `python -m streamlit run dynamic_survey_dashboard.py --server.port=8503`
3. **Upload Data**: Use the dashboard file uploader
4. **View Results**: Generated reports and visualizations

### For Developers
1. **Architecture**: Study this structure guide
2. **Configuration**: Review `config.json`
3. **Testing**: Run `python test_integration.py`
4. **Customization**: Modify modules in their respective directories

### For Advanced Users
1. **Command Line**: Use `integrated_survey_system.py` with custom parameters
2. **Batch Processing**: Script with `quick_integrated_run.py`
3. **API Integration**: Import modules programmatically
4. **Custom Reports**: Modify `report_generator.py`

## 📦 Dependencies by Module

### Core System
- `pandas`, `numpy` - Data processing
- `streamlit` - Web dashboard
- `plotly`, `matplotlib`, `seaborn` - Visualizations

### AI Components
- `sentence-transformers` - Semantic similarity
- `scikit-learn` - Machine learning
- `textblob`, `nltk` - Natural language processing

### Report Generation
- `reportlab` - PDF generation
- `weasyprint` - HTML to PDF conversion
- `ydata-profiling` - Automated EDA reports

## 🔍 Finding What You Need

### Want to...
- **Upload and analyze data quickly?** → `dynamic_survey_dashboard.py`
- **Process data via command line?** → `quick_integrated_run.py your_data.csv`
- **Customize cleaning logic?** → `agentic_ai_cleaner/app/cleaner/`
- **Modify report templates?** → `Insight Generation/insight_generation/report_generator.py`
- **Add new visualizations?** → `Insight Generation/insight_generation/visualization.py`
- **Change system settings?** → `config.json`
- **Convert file formats?** → `file_converter.py`

### Troubleshooting Location
- **Error logs**: `logs/` directory
- **Test files**: `test_integration.py`
- **Sample data**: `sample_survey_data.csv`, `demo_survey_data.csv`
- **Requirements issues**: Check `requirements_integrated.txt`

---

**🏁 Ready to explore? Start with the dashboard and work your way through the system!**

```bash
python -m streamlit run dynamic_survey_dashboard.py --server.port=8503
```