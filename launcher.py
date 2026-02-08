#!/usr/bin/env python3
"""
Simple Launcher for Integrated Survey System
Choose what you want to run from a menu.
"""

import os
import sys
import subprocess


def print_header():
    """Print the system header."""
    print("\n" + "="*60)
    print("🔬 INTEGRATED SURVEY DATA ANALYTICS SYSTEM")
    print("="*60)
    print("Choose an option:")
    print()


def print_menu():
    """Print the main menu."""
    print("1. 🚀 Run Quick Demo (Complete Pipeline)")
    print("2. 📊 Launch Interactive Dashboard")
    print("3. 🧹 Data Cleaning Only")
    print("4. 📈 Analysis Only")
    print("5. 💡 Insights Only")
    print("6. ⚙️  System Information")
    print("7. 🧪 Run Tests")
    print("8. 📖 Show Documentation")
    print("9. ❌ Exit")
    print()


def run_command(command, description):
    """Run a command with description."""
    print(f"\n{description}")
    print("-" * len(description))
    
    try:
        # Use the virtual environment Python
        venv_python = ".venv\\Scripts\\python.exe"
        if os.path.exists(venv_python):
            if command.startswith("python "):
                command = command.replace("python ", f'"{venv_python}" ', 1)
        
        result = subprocess.run(command, shell=True, cwd=os.getcwd())
        return result.returncode == 0
    except Exception as e:
        print(f"Error: {e}")
        return False


def show_system_info():
    """Show system information."""
    print("\n📋 SYSTEM INFORMATION")
    print("-" * 20)
    
    # Check Python
    venv_python = ".venv\\Scripts\\python.exe"
    if os.path.exists(venv_python):
        print("✅ Virtual Environment: Active")
        
        # Check packages
        try:
            result = subprocess.run([venv_python, "-c", 
                "import pandas, numpy, streamlit, matplotlib; print('✅ Core packages: Available')"], 
                capture_output=True, text=True)
            if result.returncode == 0:
                print(result.stdout.strip())
            else:
                print("❌ Some packages missing")
        except:
            print("❌ Package check failed")
    else:
        print("❌ Virtual Environment: Not found")
    
    # Check files
    required_files = [
        "integrated_survey_system.py",
        "quick_demo.py",
        "dashboard_data.json",
        "config.json"
    ]
    
    print("\n📁 Required Files:")
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
    
    # Check directories
    required_dirs = [
        "agentic_ai_cleaner",
        "Insight Generation",
        ".venv"
    ]
    
    print("\n📂 Required Directories:")
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✅ {dir_name}")
        else:
            print(f"❌ {dir_name}")


def show_documentation():
    """Show quick documentation."""
    print("\n📖 QUICK DOCUMENTATION")
    print("-" * 20)
    print("""
🔬 INTEGRATED SURVEY SYSTEM OVERVIEW:

This system combines three powerful modules:
1. 🧹 Data Cleaning: AI-powered data quality improvement
2. 📊 Data Analysis: Statistical and semantic analysis  
3. 💡 Insight Generation: Reports, visualizations, dashboard

📋 USAGE EXAMPLES:

Command Line:
  python integrated_survey_system.py --input-files survey.csv
  python integrated_survey_system.py --config config.json

Python API:
  from integrated_survey_system import IntegratedSurveySystem
  system = IntegratedSurveySystem()
  results = system.run_complete_pipeline(['data.csv'])

📊 DASHBOARD:
  - Launches at: http://localhost:8501
  - Interactive data exploration
  - Real-time filtering and visualization

📁 OUTPUT STRUCTURE:
  integrated_outputs/
  └── session_YYYYMMDD_HHMMSS/
      ├── cleaned_data/     # Cleaned datasets
      ├── analysis_output/  # Analysis results
      ├── insights/         # Reports & visualizations
      └── logs/            # System logs

For full documentation, see: README_INTEGRATED.md
""")


def main():
    """Main launcher function."""
    while True:
        print_header()
        print_menu()
        
        try:
            choice = input("Enter your choice (1-9): ").strip()
            
            if choice == '1':
                if run_command("python quick_demo.py", "🚀 Running Quick Demo"):
                    print("✅ Quick demo completed!")
                else:
                    print("❌ Quick demo failed!")
                    
            elif choice == '2':
                print("\n📊 Launching Dashboard...")
                print("Dashboard will open at: http://localhost:8501")
                print("Press Ctrl+C to stop the dashboard")
                input("Press Enter to start...")
                run_command('& ".venv\\Scripts\\python.exe" -m streamlit run "Insight Generation\\survey_dashboard_app.py" --server.port 8501', 
                           "Starting Streamlit Dashboard")
                    
            elif choice == '3':
                if run_command("python run_modules.py", "🧹 Running Data Cleaning Module"):
                    print("✅ Data cleaning completed!")
                else:
                    print("❌ Data cleaning failed!")
                    
            elif choice == '4':
                print("📈 Analysis module requires cleaned data.")
                print("Please run option 1 (Quick Demo) or 3 (Data Cleaning) first.")
                    
            elif choice == '5':
                print("💡 Insights module requires analyzed data.")
                print("Please run option 1 (Quick Demo) first.")
                    
            elif choice == '6':
                show_system_info()
                    
            elif choice == '7':
                if run_command("python test_integration.py", "🧪 Running Integration Tests"):
                    print("✅ Tests completed!")
                else:
                    print("❌ Tests failed!")
                    
            elif choice == '8':
                show_documentation()
                    
            elif choice == '9':
                print("\n👋 Goodbye!")
                break
                    
            else:
                print("❌ Invalid choice. Please try again.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
        
        if choice != '9':
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()