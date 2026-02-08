# Integrated Survey Data Analytics System

## Overview

The **Integrated Survey Data Analytics System** is a comprehensive solution that combines three powerful modules to provide end-to-end survey data processing, analysis, and insight generation:

1. **🧹 Data Cleaning Module** - AI-powered data cleaning and validation
2. **📊 Data Analysis Module** - Statistical analysis, sentiment analysis, and topic modeling  
3. **💡 Insight Generation Module** - Report generation, visualizations, and interactive dashboards

## Features

### 🔄 Complete Integration
- **Seamless Data Flow**: Automatic data passing between modules
- **Unified Configuration**: Single configuration file for all modules
- **Comprehensive Logging**: Centralized logging across all components
- **Error Recovery**: Robust error handling with detailed reporting

### 🚀 Flexible Execution
- **Complete Pipeline**: Run all modules in sequence
- **Partial Pipeline**: Start from any module (cleaning, analysis, or insights)
- **Command Line Interface**: Easy-to-use CLI for batch processing
- **Programmatic API**: Python API for custom integrations

### 📈 Advanced Analytics
- **AI-Powered Cleaning**: Uses sentence transformers for semantic data cleaning
- **Multi-Modal Analysis**: Statistical, sentiment, and topic analysis
- **Interactive Visualizations**: Dynamic charts and dashboards
- **Professional Reports**: HTML and PDF report generation

## Quick Start

### Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements_integrated.txt
   ```

2. **Verify Installation**:
   ```bash
   python test_integration.py
   ```

### Basic Usage

#### Command Line Interface

```bash
# Run complete pipeline
python integrated_survey_system.py --input-files data/survey1.csv data/survey2.xlsx

# Run with custom configuration
python integrated_survey_system.py --input-files data/survey.csv --config config.json

# Skip dashboard generation
python integrated_survey_system.py --input-files data/survey.csv --no-dashboard

# Start from analysis stage (with pre-cleaned data)
python integrated_survey_system.py --start-stage analysis --input-data cleaned_data.csv
```

#### Python API

```python
from integrated_survey_system import IntegratedSurveySystem

# Initialize system
system = IntegratedSurveySystem()

# Run complete pipeline
results = system.run_complete_pipeline(
    input_files=['data/survey1.csv', 'data/survey2.xlsx'],
    generate_dashboard=True
)

print(f"Pipeline completed: {results['status']}")
print(f"Output directory: {results['outputs']['session_directory']}")
```

## Configuration

### Configuration File Structure

```json
{
  "system": {
    "output_base_dir": "integrated_outputs",
    "log_level": "INFO",
    "preserve_intermediate_files": true
  },
  "cleaning": {
    "audit_only": false,
    "similarity_threshold": 0.85,
    "duplicate_threshold": 0.98
  },
  "analysis": {
    "n_topics": 5,
    "n_keywords": 10,
    "enable_sentiment_analysis": true,
    "enable_topic_modeling": true
  },
  "insights": {
    "output_formats": ["html", "pdf"],
    "dashboard_port": 8501,
    "visualization_dpi": 300
  }
}
```

### Configuration Options

#### System Configuration
- `output_base_dir`: Base directory for all outputs
- `log_level`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `preserve_intermediate_files`: Keep intermediate processing files

#### Cleaning Configuration
- `audit_only`: Run in audit mode without making changes
- `similarity_threshold`: Threshold for semantic similarity matching
- `duplicate_threshold`: Threshold for duplicate detection
- `confidence_threshold`: Confidence levels for different data types

#### Analysis Configuration
- `n_topics`: Number of topics for topic modeling
- `n_keywords`: Number of keywords to extract
- `sentiment_threshold`: Threshold for sentiment classification
- `enable_*`: Enable/disable specific analysis components

#### Insights Configuration
- `output_formats`: Report formats (html, pdf)
- `dashboard_port`: Port for dashboard server
- `visualization_dpi`: Resolution for generated charts
- `color_palette`: Color scheme for visualizations

## Module Details

### 1. Data Cleaning Module

**Purpose**: Clean and validate survey data using AI-powered techniques

**Key Features**:
- **Missing Value Imputation**: Uses semantic similarity to fill missing values
- **Type Correction**: Automatically corrects data type inconsistencies
- **Outlier Detection**: Identifies and corrects statistical outliers
- **Duplicate Removal**: Removes semantic duplicates using embeddings
- **Audit Trail**: Comprehensive logging of all corrections

**Input**: Raw CSV/Excel survey files
**Output**: Cleaned CSV file + corrections summary

### 2. Data Analysis Module

**Purpose**: Perform comprehensive statistical and semantic analysis

**Key Features**:
- **Statistical Analysis**: Descriptive statistics, correlations, distributions
- **Sentiment Analysis**: TextBlob-based sentiment scoring
- **Topic Modeling**: LDA-based topic extraction
- **Semantic Clustering**: Groups similar responses using embeddings
- **Keyword Extraction**: Identifies most frequent terms

**Input**: Cleaned survey data
**Output**: Analysis results + visualization files

### 3. Insight Generation Module

**Purpose**: Generate reports, visualizations, and interactive dashboards

**Key Features**:
- **Professional Reports**: HTML and PDF reports with embedded charts
- **Interactive Visualizations**: Plotly-based dynamic charts
- **Streamlit Dashboard**: Real-time data exploration interface
- **Pandas Profiling**: Automated EDA reports
- **Export Options**: Multiple format support

**Input**: Analyzed data + analysis results
**Output**: Reports, charts, dashboard files

## Output Structure

```
integrated_outputs/
└── session_YYYYMMDD_HHMMSS/
    ├── cleaned_data/
    │   ├── cleaned_survey_data.csv
    │   └── corrections_summary.csv
    ├── analysis_output/
    │   ├── *.png (charts)
    │   └── analysis_log.txt
    ├── insights/
    │   ├── reports/
    │   ├── visualizations/
    │   └── dashboard_data.json
    ├── logs/
    │   └── integrated_system_*.log
    ├── pipeline_results_*.json
    └── pipeline_summary_*.json
```

## Advanced Usage

### Custom Workflows

#### Cleaning-Only Workflow
```python
system = IntegratedSurveySystem()
cleaned_path, metadata = system.run_data_cleaning(['raw_data.csv'])
print(f"Cleaned data saved to: {cleaned_path}")
```

#### Analysis-Only Workflow
```python
system = IntegratedSurveySystem()
results = system.run_data_analysis('cleaned_data.csv')
print(f"Analysis completed: {len(results)} components")
```

#### Custom Configuration
```python
custom_config = {
    'cleaning': {'similarity_threshold': 0.9},
    'analysis': {'n_topics': 10},
    'insights': {'output_formats': ['html']}
}

system = IntegratedSurveySystem(custom_config)
```

### Performance Optimization

#### Large Dataset Handling
```python
config = {
    'performance': {
        'parallel_processing': True,
        'max_workers': 8,
        'chunk_size': 2000,
        'memory_optimization': True
    }
}
```

#### Memory Management
- Use `chunk_size` for large datasets
- Enable `memory_optimization` for memory-constrained environments
- Set appropriate `max_workers` based on CPU cores

### Dashboard Deployment

#### Local Dashboard
```python
# Generate dashboard
results = system.run_complete_pipeline(
    input_files=['data.csv'],
    generate_dashboard=True
)

# Launch dashboard
dashboard_url = results['outputs']['dashboard']['url']
print(f"Dashboard available at: {dashboard_url}")
```

#### Custom Dashboard Port
```python
config = {'insights': {'dashboard_port': 8502}}
system = IntegratedSurveySystem(config)
```

## Error Handling and Debugging

### Log Files
- **System Log**: `logs/integrated_system_*.log`
- **Analysis Log**: `analysis_output/analysis_log.txt`
- **Cleaning Log**: Module-specific logging

### Error Recovery
```python
try:
    results = system.run_complete_pipeline(input_files)
except Exception as e:
    # Check error details
    errors = system.results.get('errors', [])
    for error in errors:
        print(f"Stage: {error['stage']}, Error: {error['error']}")
```

### Common Issues

1. **Memory Issues**: Reduce `chunk_size` or enable `memory_optimization`
2. **Missing Dependencies**: Run `pip install -r requirements_integrated.txt`
3. **Port Conflicts**: Change `dashboard_port` in configuration
4. **File Permissions**: Ensure write access to output directories

## Testing

### Run Integration Tests
```bash
python test_integration.py
```

### Test Components
- System initialization
- Data cleaning integration
- Analysis module integration
- Insight generation integration
- Complete pipeline
- Partial pipelines
- Error handling
- Performance testing

## API Reference

### IntegratedSurveySystem Class

#### Constructor
```python
IntegratedSurveySystem(config: Optional[Dict] = None)
```

#### Methods

**`run_complete_pipeline(input_files, generate_dashboard=True)`**
- Runs the complete pipeline from data cleaning to insights
- Returns: Dictionary with results and output paths

**`run_partial_pipeline(start_stage, input_data=None, input_files=None)`**
- Runs pipeline starting from specified stage
- Stages: 'cleaning', 'analysis', 'insights'

**`run_data_cleaning(input_files)`**
- Runs only the data cleaning module
- Returns: Tuple of (cleaned_data_path, metadata)

**`run_data_analysis(cleaned_data_path)`**
- Runs only the data analysis module  
- Returns: Dictionary with analysis results

**`run_insight_generation(cleaned_data_path, analysis_results, generate_dashboard=True)`**
- Runs only the insight generation module
- Returns: Dictionary with insight outputs

## Examples

### Example 1: Complete Survey Processing
```python
from integrated_survey_system import IntegratedSurveySystem

# Initialize with custom config
config = {
    'cleaning': {'similarity_threshold': 0.9},
    'analysis': {'n_topics': 8},
    'insights': {'output_formats': ['html', 'pdf']}
}

system = IntegratedSurveySystem(config)

# Process multiple survey files
results = system.run_complete_pipeline([
    'surveys/q1_2024.csv',
    'surveys/q2_2024.csv',
    'surveys/q3_2024.xlsx'
])

# Access results
print(f"Session: {results['session_id']}")
print(f"Dashboard: {results['outputs']['dashboard']['url']}")
print(f"Reports: {results['outputs']['reports']}")
```

### Example 2: Quality Control Workflow
```python
# Step 1: Audit-only cleaning to assess data quality
audit_config = {'cleaning': {'audit_only': True}}
audit_system = IntegratedSurveySystem(audit_config)

cleaned_path, audit_results = audit_system.run_data_cleaning(['raw_survey.csv'])
print(f"Data quality issues found: {audit_results['total_corrections']}")

# Step 2: Full cleaning if quality is acceptable
if audit_results['total_corrections'] < 100:  # Threshold
    production_system = IntegratedSurveySystem()
    final_results = production_system.run_complete_pipeline(['raw_survey.csv'])
```

### Example 3: Research Pipeline
```python
# Specialized configuration for research
research_config = {
    'analysis': {
        'n_topics': 15,
        'n_keywords': 20,
        'enable_semantic_clustering': True
    },
    'insights': {
        'output_formats': ['pdf'],
        'enable_pandas_profiling': True
    }
}

system = IntegratedSurveySystem(research_config)
results = system.run_complete_pipeline(['research_survey.csv'])

# Generate additional custom analysis
# ... custom research code ...
```

## Troubleshooting

### Common Solutions

**1. Module Import Errors**
```bash
# Ensure correct directory structure
python -c "import integrated_survey_system; print('Import successful')"
```

**2. Memory Issues with Large Datasets**
```python
config = {
    'performance': {
        'chunk_size': 500,  # Reduce chunk size
        'memory_optimization': True
    }
}
```

**3. Dashboard Not Loading**
```python
# Check port availability
config = {'insights': {'dashboard_port': 8502}}  # Try different port
```

**4. Slow Processing**
```python
config = {
    'performance': {
        'parallel_processing': True,
        'max_workers': 4
    }
}
```

## Support and Contributing

### Getting Help
1. Check the log files for detailed error messages
2. Run integration tests to verify setup
3. Review configuration options
4. Check system requirements

### Contributing
1. Follow existing code style
2. Add tests for new features
3. Update documentation
4. Test with various data formats

## License

This integrated system combines multiple modules and is part of the Agentic AI Survey Data Analytics project.

---

**Version**: 1.0.0  
**Last Updated**: September 23, 2025  
**Compatibility**: Python 3.8+