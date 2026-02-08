#!/usr/bin/env python3
"""
Simple Demo - Survey Analytics System
A lightweight demonstration without heavy model downloads
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json
from datetime import datetime
import os

def create_sample_data():
    """Create sample survey data for demonstration"""
    np.random.seed(42)
    
    # Sample survey responses
    data = {
        'response_id': list(range(1, 101)),
        'age': np.random.randint(18, 75, 100).astype(float),
        'satisfaction': np.random.choice(['Very Satisfied', 'Satisfied', 'Neutral', 'Dissatisfied', 'Very Dissatisfied'], 100).tolist(),
        'rating': np.random.randint(1, 6, 100).astype(float),
        'feedback': [f"This is sample feedback {i}" for i in range(1, 101)],
        'category': np.random.choice(['Product', 'Service', 'Support', 'Pricing'], 100).tolist(),
        'completion_time': np.random.normal(15, 5, 100),  # minutes
        'source': np.random.choice(['Web', 'Mobile', 'Email', 'Phone'], 100).tolist()
    }
    
    # Add some missing data to simulate real-world conditions
    missing_indices = np.random.choice(100, 15, replace=False)
    for idx in missing_indices[:5]:
        data['satisfaction'][idx] = None
    for idx in missing_indices[5:10]:
        data['rating'][idx] = None
    for idx in missing_indices[10:]:
        data['completion_time'][idx] = None
    
    return pd.DataFrame(data)

def basic_analysis(df):
    """Perform basic analysis on the survey data"""
    results = {
        'timestamp': datetime.now().isoformat(),
        'total_responses': len(df),
        'missing_data': df.isnull().sum().to_dict(),
        'satisfaction_distribution': df['satisfaction'].value_counts().to_dict() if 'satisfaction' in df.columns else {},
        'average_rating': float(df['rating'].mean()) if 'rating' in df.columns else None,
        'completion_time_stats': {
            'mean': float(df['completion_time'].mean()) if 'completion_time' in df.columns else None,
            'median': float(df['completion_time'].median()) if 'completion_time' in df.columns else None,
            'std': float(df['completion_time'].std()) if 'completion_time' in df.columns else None
        },
        'category_breakdown': df['category'].value_counts().to_dict() if 'category' in df.columns else {},
        'source_breakdown': df['source'].value_counts().to_dict() if 'source' in df.columns else {}
    }
    return results

def create_visualizations(df, output_dir):
    """Create basic visualizations"""
    os.makedirs(output_dir, exist_ok=True)
    
    # Set style
    plt.style.use('default')
    sns.set_palette("husl")
    
    # 1. Satisfaction Distribution
    if 'satisfaction' in df.columns:
        plt.figure(figsize=(10, 6))
        satisfaction_counts = df['satisfaction'].value_counts()
        plt.pie(satisfaction_counts.values, labels=satisfaction_counts.index, autopct='%1.1f%%')
        plt.title('Customer Satisfaction Distribution')
        plt.savefig(os.path.join(output_dir, 'satisfaction_distribution.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 2. Rating vs Age
    if 'rating' in df.columns and 'age' in df.columns:
        plt.figure(figsize=(10, 6))
        plt.scatter(df['age'], df['rating'], alpha=0.6)
        plt.xlabel('Age')
        plt.ylabel('Rating')
        plt.title('Rating vs Age')
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, 'rating_vs_age.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    # 3. Category Performance
    if 'category' in df.columns and 'rating' in df.columns:
        plt.figure(figsize=(10, 6))
        category_ratings = df.groupby('category')['rating'].mean().sort_values(ascending=False)
        category_ratings.plot(kind='bar')
        plt.title('Average Rating by Category')
        plt.ylabel('Average Rating')
        plt.xlabel('Category')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, 'category_performance.png'), dpi=300, bbox_inches='tight')
        plt.close()
    
    print(f"✅ Visualizations saved to: {output_dir}")

def generate_simple_report(analysis_results, output_file):
    """Generate a simple HTML report"""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Survey Analysis Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h1 {{ color: #2E86AB; }}
            h2 {{ color: #A23B72; }}
            .metric {{ background: #f0f8ff; padding: 10px; margin: 10px 0; border-radius: 5px; }}
            .highlight {{ color: #2E86AB; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>🔍 Survey Analysis Report</h1>
        <p><strong>Generated:</strong> {analysis_results['timestamp']}</p>
        
        <h2>📊 Overview</h2>
        <div class="metric">
            <strong>Total Responses:</strong> <span class="highlight">{analysis_results['total_responses']}</span>
        </div>
        
        <h2>⭐ Satisfaction Analysis</h2>
        <div class="metric">
            <strong>Satisfaction Distribution:</strong><br>
            {dict_to_html_list(analysis_results.get('satisfaction_distribution', {}))}
        </div>
        
        <h2>📈 Rating Analysis</h2>
        <div class="metric">
            <strong>Average Rating:</strong> <span class="highlight">{analysis_results.get('average_rating', 'N/A'):.2f}/5</span>
        </div>
        
        <h2>⏱️ Completion Time</h2>
        <div class="metric">
            <strong>Average Time:</strong> {analysis_results['completion_time_stats'].get('mean', 'N/A'):.1f} minutes<br>
            <strong>Median Time:</strong> {analysis_results['completion_time_stats'].get('median', 'N/A'):.1f} minutes
        </div>
        
        <h2>📱 Source Breakdown</h2>
        <div class="metric">
            {dict_to_html_list(analysis_results.get('source_breakdown', {}))}
        </div>
        
        <h2>🏷️ Category Performance</h2>
        <div class="metric">
            {dict_to_html_list(analysis_results.get('category_breakdown', {}))}
        </div>
        
        <hr>
        <p><em>Report generated by Integrated Survey Analytics System</em></p>
    </body>
    </html>
    """
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Report saved to: {output_file}")

def dict_to_html_list(d):
    """Convert dictionary to HTML list"""
    if not d:
        return "No data available"
    return "<ul>" + "".join([f"<li><strong>{k}:</strong> {v}</li>" for k, v in d.items()]) + "</ul>"

def run_simple_demo():
    """Run the simple demonstration"""
    print("🚀 Starting Simple Survey Analytics Demo...")
    print("=" * 50)
    
    # Create sample data
    print("📝 Creating sample survey data...")
    df = create_sample_data()
    print(f"✅ Created {len(df)} sample responses")
    
    # Save sample data
    data_file = "sample_survey_data.csv"
    df.to_csv(data_file, index=False)
    print(f"✅ Sample data saved to: {data_file}")
    
    # Perform analysis
    print("\n🔍 Performing analysis...")
    results = basic_analysis(df)
    print("✅ Analysis complete!")
    
    # Create visualizations
    print("\n📊 Creating visualizations...")
    viz_dir = "simple_demo_visualizations"
    create_visualizations(df, viz_dir)
    
    # Generate report
    print("\n📄 Generating report...")
    report_file = "simple_demo_report.html"
    generate_simple_report(results, report_file)
    
    # Save results as JSON
    results_file = "simple_demo_results.json"
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print(f"✅ Results saved to: {results_file}")
    
    print("\n" + "=" * 50)
    print("🎉 Simple Demo Complete!")
    print("\nGenerated Files:")
    print(f"📊 Data: {data_file}")
    print(f"📈 Visualizations: {viz_dir}/")
    print(f"📄 Report: {report_file}")
    print(f"🔧 Results: {results_file}")
    print("\n💡 Tip: Open the HTML report in your browser to view results!")
    
    return results

if __name__ == "__main__":
    try:
        results = run_simple_demo()
        print(f"\n✨ Demo completed successfully!")
    except Exception as e:
        print(f"❌ Error during demo: {e}")
        import traceback
        traceback.print_exc()