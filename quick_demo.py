#!/usr/bin/env python3
"""
Quick Demo of Integrated Survey Data Analytics System
This script creates sample data and runs the complete pipeline.
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime
from integrated_survey_system import IntegratedSurveySystem


def create_demo_data():
    """Create sample survey data for demonstration."""
    print("Creating sample survey data...")
    
    np.random.seed(42)
    n_responses = 100
    
    # Generate realistic survey data
    data = {
        'response_id': range(1, n_responses + 1),
        'timestamp': [datetime.now().strftime('%Y-%m-%d %H:%M:%S') for _ in range(n_responses)],
        'age': np.random.choice([np.nan, *np.random.normal(35, 12, n_responses-5).astype(int)], n_responses),
        'gender': np.random.choice(['Male', 'Female', 'Other'], n_responses),
        'education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD'], n_responses),
        'income_bracket': np.random.choice(['<30k', '30-60k', '60-100k', '>100k'], n_responses),
        'satisfaction_overall': np.random.uniform(1, 5, n_responses),
        'satisfaction_product': np.random.uniform(1, 5, n_responses),
        'likelihood_recommend': np.random.uniform(1, 10, n_responses),
        'feedback_text': [
            f"Feedback {i}: " + np.random.choice([
                'Great service and excellent quality!',
                'Good experience overall.',
                'Could be improved in some areas.',
                'Very satisfied with the product.',
                'Average service, nothing special.'
            ]) for i in range(1, n_responses + 1)
        ]
    }
    
    df = pd.DataFrame(data)
    
    # Add some data quality issues for cleaning demonstration
    # Missing values
    df.loc[np.random.choice(df.index, 8, replace=False), 'age'] = np.nan
    df.loc[np.random.choice(df.index, 5, replace=False), 'income_bracket'] = np.nan
    
    # Outliers
    outlier_indices = np.random.choice(df.index, 3, replace=False)
    df.loc[outlier_indices, 'age'] = [200, 300, 150]  # Age outliers
    
    # Save to file
    filename = "demo_survey_data.csv"
    df.to_csv(filename, index=False)
    print(f"✅ Demo data created: {filename} ({len(df)} rows)")
    
    return filename


def run_demo():
    """Run the integrated survey system demo."""
    print("\n" + "="*60)
    print("INTEGRATED SURVEY ANALYTICS SYSTEM - QUICK DEMO")
    print("="*60)
    
    # Step 1: Create demo data
    demo_file = create_demo_data()
    
    # Step 2: Initialize system
    print("\nInitializing integrated system...")
    system = IntegratedSurveySystem()
    
    # Step 3: Run complete pipeline
    print("Running complete pipeline...")
    try:
        results = system.run_complete_pipeline(
            input_files=[demo_file],
            generate_dashboard=False  # Skip dashboard for this quick demo
        )
        
        print(f"\n✅ DEMO COMPLETED SUCCESSFULLY!")
        print("="*60)
        print(f"Session ID: {results['session_id']}")
        print(f"Status: {results['status']}")
        print(f"Output Directory: {results['outputs']['session_directory']}")
        print(f"Dataset Shape: {results['statistics']['dataset_shape']}")
        print(f"Corrections Made: {results['statistics']['total_corrections']}")
        print(f"Total Errors: {results['statistics']['total_errors']}")
        
        # Show output files
        print(f"\nGenerated Outputs:")
        for output_type, path in results['outputs'].items():
            if isinstance(path, str) and os.path.exists(path):
                print(f"  - {output_type}: {path}")
        
        # Clean up demo file
        if os.path.exists(demo_file):
            os.remove(demo_file)
            print(f"\n🧹 Cleaned up demo file: {demo_file}")
        
        return results
        
    except Exception as e:
        print(f"\n❌ Demo failed with error: {str(e)}")
        # Clean up demo file even on failure
        if os.path.exists(demo_file):
            os.remove(demo_file)
        return None


def show_dashboard_instructions(results):
    """Show instructions for launching the dashboard."""
    if results and 'dashboard' in results['outputs']:
        print(f"\n📊 DASHBOARD INSTRUCTIONS:")
        print("="*60)
        print("To launch the interactive dashboard:")
        print(f"1. Navigate to: {results['outputs']['session_directory']}")
        print("2. Run: streamlit run survey_dashboard_app.py")
        print("3. Open your browser to the displayed URL")


if __name__ == "__main__":
    # Run the demo
    results = run_demo()
    
    if results:
        show_dashboard_instructions(results)
        print(f"\n🎉 Demo completed! Check the output directory for results.")
    else:
        print(f"\n❌ Demo failed. Please check the error messages above.")