#!/usr/bin/env python3
"""
Example Usage of Integrated Survey Data Analytics System

This script demonstrates various ways to use the integrated system.
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime
from integrated_survey_system import IntegratedSurveySystem


def create_sample_survey_data(filename="sample_survey.csv", n_responses=200):
    """Create sample survey data for demonstration."""
    print(f"Creating sample survey data: {filename}")
    
    np.random.seed(42)
    
    # Generate realistic survey data
    data = {
        'response_id': range(1, n_responses + 1),
        'timestamp': [datetime.now().strftime('%Y-%m-%d %H:%M:%S') for _ in range(n_responses)],
        'age': np.random.choice([np.nan, *np.random.normal(35, 12, n_responses-10).astype(int)], n_responses),
        'gender': np.random.choice(['Male', 'Female', 'Other', np.nan], n_responses, p=[0.45, 0.45, 0.08, 0.02]),
        'education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], n_responses),
        'income_bracket': np.random.choice(['<30k', '30-60k', '60-100k', '>100k'], n_responses),
        'location': np.random.choice(['Urban', 'Suburban', 'Rural'], n_responses),
        'satisfaction_overall': np.random.uniform(1, 5, n_responses),
        'satisfaction_product': np.random.uniform(1, 5, n_responses),
        'satisfaction_service': np.random.uniform(1, 5, n_responses),
        'satisfaction_support': np.random.uniform(1, 5, n_responses),
        'likelihood_recommend': np.random.uniform(1, 10, n_responses),
        'purchase_frequency': np.random.choice(['Daily', 'Weekly', 'Monthly', 'Rarely'], n_responses),
        'feedback_text': [
            f"Response {i}: " + np.random.choice([
                'Great product and excellent service!',
                'Good overall experience, could improve support.',
                'Amazing quality, will definitely recommend.',
                'Average experience, nothing special.',
                'Disappointed with the service quality.',
                'Excellent value for money!',
                'Could be better, but satisfactory.',
                'Outstanding customer service experience.',
                'Product quality exceeded expectations.',
                'Will continue using this service.'
            ]) for i in range(1, n_responses + 1)
        ]
    }
    
    df = pd.DataFrame(data)
    
    # Add some realistic data quality issues
    # Missing values (already added some)
    df.loc[np.random.choice(df.index, 15, replace=False), 'income_bracket'] = np.nan
    df.loc[np.random.choice(df.index, 8, replace=False), 'education'] = np.nan
    
    # Outliers
    outlier_indices = np.random.choice(df.index, 5, replace=False)
    df.loc[outlier_indices, 'age'] = [200, 300, 500, 150, 250]  # Age outliers
    
    # Duplicates (add a few duplicate rows)
    duplicate_rows = df.sample(3).copy()
    df = pd.concat([df, duplicate_rows], ignore_index=True)
    
    # Save to file
    df.to_csv(filename, index=False)
    print(f"✅ Sample data created: {filename} ({len(df)} rows, {len(df.columns)} columns)")
    
    return filename


def example_1_complete_pipeline():
    """Example 1: Run the complete pipeline with default settings."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Complete Pipeline with Default Settings")
    print("="*60)
    
    # Create sample data
    data_file = create_sample_survey_data("example1_survey.csv")
    
    try:
        # Initialize system with default configuration
        system = IntegratedSurveySystem()
        
        # Run complete pipeline
        print("Running complete pipeline...")
        results = system.run_complete_pipeline(
            input_files=[data_file],
            generate_dashboard=True
        )
        
        # Display results
        print(f"\n✅ Pipeline completed successfully!")
        print(f"   Session ID: {results['session_id']}")
        print(f"   Status: {results['status']}")
        print(f"   Output Directory: {results['outputs']['session_directory']}")
        print(f"   Dataset Shape: {results['statistics']['dataset_shape']}")
        print(f"   Total Corrections: {results['statistics']['total_corrections']}")
        
        if 'dashboard' in results['outputs']:
            print(f"   Dashboard URL: {results['outputs']['dashboard'].get('url', 'N/A')}")
        
        return results
        
    except Exception as e:
        print(f"❌ Example 1 failed: {str(e)}")
        return None


def example_2_custom_configuration():
    """Example 2: Run pipeline with custom configuration."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Custom Configuration")
    print("="*60)
    
    # Create sample data
    data_file = create_sample_survey_data("example2_survey.csv")
    
    # Custom configuration
    custom_config = {
        'system': {
            'output_base_dir': 'custom_outputs',
            'log_level': 'DEBUG'
        },
        'cleaning': {
            'similarity_threshold': 0.9,  # Stricter similarity
            'duplicate_threshold': 0.95   # Stricter duplicates
        },
        'analysis': {
            'n_topics': 8,               # More topics
            'n_keywords': 15,            # More keywords
            'enable_sentiment_analysis': True,
            'enable_topic_modeling': True
        },
        'insights': {
            'output_formats': ['html', 'pdf'],  # Both formats
            'dashboard_port': 8502,             # Custom port
            'visualization_dpi': 300            # High resolution
        }
    }
    
    try:
        # Initialize with custom config
        system = IntegratedSurveySystem(custom_config)
        
        print("Running pipeline with custom configuration...")
        results = system.run_complete_pipeline(
            input_files=[data_file],
            generate_dashboard=False  # Skip dashboard for this example
        )
        
        print(f"\n✅ Custom pipeline completed!")
        print(f"   Configuration applied successfully")
        print(f"   Output Directory: {results['outputs']['session_directory']}")
        print(f"   Reports Generated: {len(results['outputs'].get('reports', {}))}")
        
        return results
        
    except Exception as e:
        print(f"❌ Example 2 failed: {str(e)}")
        return None


def example_3_partial_pipeline():
    """Example 3: Run partial pipeline starting from different stages."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Partial Pipeline Execution")
    print("="*60)
    
    # Create sample data
    data_file = create_sample_survey_data("example3_survey.csv")
    
    try:
        system = IntegratedSurveySystem()
        
        # Step 1: Clean data only
        print("Step 1: Data Cleaning Only")
        cleaned_path, cleaning_metadata = system.run_data_cleaning([data_file])
        print(f"   Cleaned data: {cleaned_path}")
        print(f"   Corrections made: {cleaning_metadata['total_corrections']}")
        
        # Step 2: Create new system instance and run from analysis
        system2 = IntegratedSurveySystem()
        print("\nStep 2: Starting from Analysis Stage")
        results = system2.run_partial_pipeline(
            start_stage='analysis',
            input_data=cleaned_path
        )
        print(f"   Analysis and insights completed")
        print(f"   Session: {results['session_id']}")
        
        # Step 3: Insights only (new system instance)
        system3 = IntegratedSurveySystem()
        print("\nStep 3: Insights Generation Only")
        insights_results = system3.run_partial_pipeline(
            start_stage='insights',
            input_data=cleaned_path
        )
        print(f"   Insights generated: {insights_results['session_id']}")
        
        print(f"\n✅ All partial pipeline examples completed!")
        return results
        
    except Exception as e:
        print(f"❌ Example 3 failed: {str(e)}")
        return None


def example_4_multiple_files():
    """Example 4: Process multiple survey files."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Multiple File Processing")
    print("="*60)
    
    # Create multiple sample files
    files = []
    for i in range(3):
        filename = f"survey_q{i+1}_2024.csv"
        files.append(create_sample_survey_data(filename, n_responses=150))
    
    try:
        system = IntegratedSurveySystem()
        
        print(f"Processing {len(files)} survey files...")
        results = system.run_complete_pipeline(
            input_files=files,
            generate_dashboard=True
        )
        
        print(f"\n✅ Multiple file processing completed!")
        print(f"   Combined dataset shape: {results['statistics']['dataset_shape']}")
        print(f"   Total corrections across all files: {results['statistics']['total_corrections']}")
        
        return results
        
    except Exception as e:
        print(f"❌ Example 4 failed: {str(e)}")
        return None


def example_5_quality_assessment():
    """Example 5: Data quality assessment workflow."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Data Quality Assessment")
    print("="*60)
    
    # Create sample data with more quality issues
    data_file = create_sample_survey_data("quality_test_survey.csv", n_responses=100)
    
    try:
        # Step 1: Audit-only mode to assess quality
        audit_config = {
            'cleaning': {'audit_only': True},
            'system': {'log_level': 'INFO'}
        }
        
        audit_system = IntegratedSurveySystem(audit_config)
        print("Step 1: Running audit-only data cleaning...")
        
        cleaned_path, audit_results = audit_system.run_data_cleaning([data_file])
        
        print(f"   Audit Results:")
        print(f"   - Total potential corrections: {audit_results['total_corrections']}")
        print(f"   - Dataset shape: {audit_results['dataset_shape']}")
        
        # Step 2: Decide whether to proceed based on quality
        quality_threshold = 50  # Maximum acceptable corrections
        
        if audit_results['total_corrections'] <= quality_threshold:
            print(f"\n✅ Data quality acceptable (≤{quality_threshold} corrections needed)")
            print("Step 2: Proceeding with full pipeline...")
            
            # Run full pipeline
            production_system = IntegratedSurveySystem()
            results = production_system.run_complete_pipeline([data_file])
            
            print(f"   Production pipeline completed: {results['session_id']}")
            return results
            
        else:
            print(f"\n⚠️  Data quality needs attention ({audit_results['total_corrections']} corrections needed)")
            print("Recommendation: Review data quality before proceeding")
            return audit_results
            
    except Exception as e:
        print(f"❌ Example 5 failed: {str(e)}")
        return None


def cleanup_example_files():
    """Clean up example files created during demonstrations."""
    example_files = [
        "example1_survey.csv", "example2_survey.csv", "example3_survey.csv",
        "survey_q1_2024.csv", "survey_q2_2024.csv", "survey_q3_2024.csv",
        "quality_test_survey.csv"
    ]
    
    cleaned_count = 0
    for file in example_files:
        if os.path.exists(file):
            os.remove(file)
            cleaned_count += 1
    
    if cleaned_count > 0:
        print(f"\n🧹 Cleaned up {cleaned_count} example files")


def main():
    """Run all examples."""
    print("INTEGRATED SURVEY DATA ANALYTICS SYSTEM")
    print("Example Usage Demonstrations")
    print("="*60)
    
    examples = [
        ("Complete Pipeline", example_1_complete_pipeline),
        ("Custom Configuration", example_2_custom_configuration),
        ("Partial Pipeline", example_3_partial_pipeline),
        ("Multiple Files", example_4_multiple_files),
        ("Quality Assessment", example_5_quality_assessment)
    ]
    
    successful_examples = 0
    
    for example_name, example_func in examples:
        try:
            result = example_func()
            if result is not None:
                successful_examples += 1
        except Exception as e:
            print(f"❌ {example_name} failed with error: {str(e)}")
    
    # Summary
    print("\n" + "="*60)
    print("EXAMPLES SUMMARY")
    print("="*60)
    print(f"✅ Successful examples: {successful_examples}/{len(examples)}")
    
    if successful_examples == len(examples):
        print("🎉 All examples completed successfully!")
    else:
        print(f"⚠️  {len(examples) - successful_examples} examples had issues")
    
    print("\nGenerated outputs can be found in:")
    print("  - integrated_outputs/ (default)")
    print("  - custom_outputs/ (custom config example)")
    
    # Clean up example files
    cleanup_example_files()
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()