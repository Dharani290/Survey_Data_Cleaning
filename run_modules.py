#!/usr/bin/env python3
"""
Simple Module Runner for Integrated Survey System
Run individual modules or the complete pipeline.
"""

import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime


def create_sample_data(filename="sample_data.csv", n_rows=50):
    """Create simple sample data."""
    print(f"Creating sample data: {filename}")
    
    np.random.seed(42)
    data = {
        'id': range(1, n_rows + 1),
        'name': [f'Person_{i}' for i in range(1, n_rows + 1)],
        'age': np.random.randint(18, 80, n_rows),
        'gender': np.random.choice(['Male', 'Female', 'Other'], n_rows),
        'satisfaction': np.random.uniform(1, 5, n_rows),
        'feedback': [f'Feedback {i}' for i in range(1, n_rows + 1)]
    }
    
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"✅ Created {filename} with {len(df)} rows")
    return filename


def run_data_cleaning_only():
    """Run only data cleaning module."""
    print("\n=== DATA CLEANING MODULE ===")
    
    # Create sample data
    data_file = create_sample_data("cleaning_test.csv")
    
    try:
        from integrated_survey_system import IntegratedSurveySystem
        system = IntegratedSurveySystem()
        
        cleaned_path, metadata = system.run_data_cleaning([data_file])
        
        print(f"✅ Data cleaning completed!")
        print(f"   Input: {data_file}")
        print(f"   Output: {cleaned_path}")
        print(f"   Corrections: {metadata['total_corrections']}")
        
        # Clean up
        if os.path.exists(data_file):
            os.remove(data_file)
        
        return cleaned_path
        
    except Exception as e:
        print(f"❌ Data cleaning failed: {e}")
        if os.path.exists(data_file):
            os.remove(data_file)
        return None


def run_streamlit_dashboard():
    """Run the Streamlit dashboard."""
    print("\n=== STREAMLIT DASHBOARD ===")
    
    # Create sample data for dashboard
    data_file = create_sample_data("dashboard_data.csv", 100)
    
    try:
        # Create dashboard data
        import json
        from pathlib import Path
        
        df = pd.read_csv(data_file)
        
        # Prepare dashboard data
        dashboard_data = {
            'dataset': df.to_dict('records'),
            'analysis_results': {
                'sentiment_analysis': {
                    'distribution': {'positive': 0.6, 'neutral': 0.25, 'negative': 0.15}
                },
                'topic_extraction': {
                    'topics': ['Service Quality', 'Product Features', 'Customer Support']
                }
            },
            'summary_stats': {
                'total_responses': len(df),
                'total_questions': len(df.columns),
                'data_quality_score': 8.5,
                'response_rate': 95.0
            },
            'filter_options': {
                'categorical': ['gender'],
                'numerical': ['age', 'satisfaction']
            }
        }
        
        # Save dashboard data
        with open('dashboard_data.json', 'w') as f:
            json.dump(dashboard_data, f, indent=2)
        
        print("✅ Dashboard data prepared!")
        print("To launch dashboard:")
        print("  streamlit run \"Insight Generation/survey_dashboard_app.py\"")
        print("  Then open your browser to the displayed URL")
        
        # Clean up
        if os.path.exists(data_file):
            os.remove(data_file)
        
        return True
        
    except Exception as e:
        print(f"❌ Dashboard preparation failed: {e}")
        if os.path.exists(data_file):
            os.remove(data_file)
        return False


def show_menu():
    """Show interactive menu."""
    print("\n" + "="*50)
    print("INTEGRATED SURVEY SYSTEM - MODULE RUNNER")
    print("="*50)
    print("1. Run Data Cleaning Only")
    print("2. Prepare Streamlit Dashboard")
    print("3. Run Complete Pipeline (Quick Demo)")
    print("4. Show System Info")
    print("5. Exit")
    print("="*50)


def show_system_info():
    """Show system information."""
    print("\n=== SYSTEM INFORMATION ===")
    
    try:
        import pandas as pd
        import numpy as np
        import matplotlib
        import streamlit
        from integrated_survey_system import IntegratedSurveySystem
        
        print("✅ All core packages available:")
        print(f"   - Pandas: {pd.__version__}")
        print(f"   - NumPy: {np.__version__}")
        print(f"   - Matplotlib: {matplotlib.__version__}")
        print(f"   - Streamlit: {streamlit.__version__}")
        
        # Test system initialization
        system = IntegratedSurveySystem()
        print(f"   - Integrated System: Ready")
        print(f"   - Session ID: {system.session_id}")
        
        # Show available modules
        print(f"\nAvailable Modules:")
        print(f"   - Data Cleaning: ✅")
        print(f"   - Data Analysis: ✅") 
        print(f"   - Insight Generation: ✅")
        
        return True
        
    except Exception as e:
        print(f"❌ System check failed: {e}")
        return False


def main():
    """Main interactive menu."""
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                run_data_cleaning_only()
                
            elif choice == '2':
                run_streamlit_dashboard()
                
            elif choice == '3':
                print("\nRunning quick demo...")
                os.system("python quick_demo.py")
                
            elif choice == '4':
                show_system_info()
                
            elif choice == '5':
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice. Please try again.")
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()