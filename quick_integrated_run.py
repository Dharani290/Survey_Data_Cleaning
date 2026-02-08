#!/usr/bin/env python3
"""
Quick Run - Integrated Survey System
Lightweight version that demonstrates all components without heavy model downloads
"""

import pandas as pd
import json
import os
from datetime import datetime
import sys
from pathlib import Path

def quick_data_cleaning(input_file):
    """Quick data cleaning without AI models"""
    print(f"🧹 Loading and cleaning data from: {input_file}")
    
    # Load data
    df = pd.read_csv(input_file)
    original_count = len(df)
    
    # Basic cleaning
    # Remove completely empty rows
    df = df.dropna(how='all')
    
    # Fill missing satisfaction values with 'Unknown'
    if 'satisfaction' in df.columns:
        df['satisfaction'] = df['satisfaction'].fillna('Unknown')
    
    # Fill missing numeric ratings with median
    if 'rating' in df.columns:
        median_rating = df['rating'].median()
        df['rating'] = df['rating'].fillna(median_rating)
    
    # Remove duplicate response IDs if they exist
    if 'response_id' in df.columns:
        df = df.drop_duplicates(subset=['response_id'])
    
    cleaned_count = len(df)
    
    print(f"✅ Cleaning complete: {original_count} → {cleaned_count} responses")
    
    return df, {
        'original_count': original_count,
        'cleaned_count': cleaned_count,
        'duplicates_removed': original_count - cleaned_count,
        'cleaning_timestamp': datetime.now().isoformat()
    }

def quick_analysis(df):
    """Quick analysis without NLP models"""
    print("📊 Performing statistical analysis...")
    
    analysis_results = {
        'timestamp': datetime.now().isoformat(),
        'total_responses': len(df),
        'data_quality': {
            'completeness': (1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100,
            'missing_data_by_column': df.isnull().sum().to_dict()
        }
    }
    
    # Satisfaction analysis
    if 'satisfaction' in df.columns:
        satisfaction_dist = df['satisfaction'].value_counts().to_dict()
        analysis_results['satisfaction_analysis'] = {
            'distribution': satisfaction_dist,
            'most_common': df['satisfaction'].mode().iloc[0] if not df['satisfaction'].mode().empty else 'N/A'
        }
    
    # Rating analysis
    if 'rating' in df.columns:
        ratings = df['rating'].dropna()
        analysis_results['rating_analysis'] = {
            'mean': float(ratings.mean()),
            'median': float(ratings.median()),
            'std': float(ratings.std()),
            'min': float(ratings.min()),
            'max': float(ratings.max()),
            'distribution': ratings.value_counts().sort_index().to_dict()
        }
    
    # Category analysis
    if 'category' in df.columns:
        analysis_results['category_analysis'] = {
            'distribution': df['category'].value_counts().to_dict(),
            'total_categories': df['category'].nunique()
        }
    
    # Source analysis
    if 'source' in df.columns:
        analysis_results['source_analysis'] = {
            'distribution': df['source'].value_counts().to_dict(),
            'total_sources': df['source'].nunique()
        }
    
    # Age demographics
    if 'age' in df.columns:
        ages = df['age'].dropna()
        analysis_results['demographics'] = {
            'age_stats': {
                'mean': float(ages.mean()),
                'median': float(ages.median()),
                'min': float(ages.min()),
                'max': float(ages.max())
            },
            'age_groups': {
                '18-25': len(ages[(ages >= 18) & (ages <= 25)]),
                '26-35': len(ages[(ages >= 26) & (ages <= 35)]),
                '36-45': len(ages[(ages >= 36) & (ages <= 45)]),
                '46-55': len(ages[(ages >= 46) & (ages <= 55)]),
                '56+': len(ages[ages >= 56])
            }
        }
    
    print("✅ Analysis complete!")
    return analysis_results

def generate_quick_insights(analysis_results):
    """Generate dynamic insights for any survey data"""
    print("💡 Generating insights...")
    
    insights = {
        'timestamp': datetime.now().isoformat(),
        'key_findings': [],
        'recommendations': [],
        'data_insights': [],
        'performance_metrics': {},
        'summary_stats': {}
    }
    
    # Response volume insight
    total_responses = analysis_results['total_responses']
    insights['key_findings'].append(f"Analyzed {total_responses:,} survey responses")
    
    # Data quality insight
    completeness = analysis_results['data_quality']['completeness']
    insights['key_findings'].append(f"Data completeness: {completeness:.1f}%")
    
    if completeness < 70:
        insights['recommendations'].append("⚠️ Low data completeness detected. Consider improving data collection processes")
    elif completeness > 95:
        insights['data_insights'].append("✅ Excellent data quality with minimal missing values")
    elif completeness < 80:
        insights['recommendations'].append("📊 Consider improving data collection processes to reduce missing values")
    
    # Dynamic analysis based on actual data columns
    # Satisfaction insights - look for any satisfaction-related columns
    satisfaction_keys = [k for k in analysis_results.keys() if 'satisfaction' in k.lower() and 'analysis' in k]
    for sat_key in satisfaction_keys:
        sat_data = analysis_results[sat_key]
        most_common = sat_data['most_common']
        insights['key_findings'].append(f"Most common satisfaction level: {most_common}")
        
        satisfaction_dist = sat_data['distribution']
        # Dynamic positive/negative detection
        positive_responses = sum(count for response, count in satisfaction_dist.items() 
                               if any(word in response.lower() for word in ['satisfied', 'good', 'excellent', 'positive', 'happy']))
        negative_responses = sum(count for response, count in satisfaction_dist.items() 
                               if any(word in response.lower() for word in ['dissatisfied', 'poor', 'bad', 'negative', 'unhappy']))
        
        if positive_responses > negative_responses:
            insights['data_insights'].append("😊 Overall sentiment is positive")
            insights['performance_metrics']['satisfaction_ratio'] = positive_responses / max(negative_responses, 1)
        else:
            insights['recommendations'].append("📢 Focus on addressing negative feedback patterns")
    
    # Rating insights - look for any rating/score columns
    rating_keys = [k for k in analysis_results.keys() if any(word in k.lower() for word in ['rating', 'score']) and 'analysis' in k]
    for rating_key in rating_keys:
        rating_data = analysis_results[rating_key]
        mean_rating = rating_data['mean']
        max_rating = rating_data.get('max', 5)  # Assume 5-point scale if not specified
        
        col_name = rating_key.replace('_analysis', '')
        insights['key_findings'].append(f"Average {col_name}: {mean_rating:.2f}/{max_rating}")
        
        # Dynamic performance assessment
        rating_percentage = (mean_rating / max_rating) * 100
        insights['performance_metrics'][col_name] = rating_percentage
        
        if rating_percentage >= 80:
            insights['data_insights'].append(f"🌟 Strong performance in {col_name} ({rating_percentage:.1f}%)")
        elif rating_percentage >= 60:
            insights['recommendations'].append(f"📈 Opportunity to improve {col_name} (currently {rating_percentage:.1f}%)")
        else:
            insights['recommendations'].append(f"🚨 Urgent attention needed for {col_name} (only {rating_percentage:.1f}%)")
    
    # Category insights - look for any category columns
    category_keys = [k for k in analysis_results.keys() if 'category' in k.lower() and 'analysis' in k]
    for cat_key in category_keys:
        categories = analysis_results[cat_key]['distribution']
        top_category = max(categories.items(), key=lambda x: x[1])
        col_name = cat_key.replace('_analysis', '')
        insights['key_findings'].append(f"Most feedback relates to {col_name}: {top_category[0]} ({top_category[1]} responses)")
        
        # Diversity insight
        unique_categories = len(categories)
        if unique_categories > 10:
            insights['data_insights'].append(f"🌈 High diversity in {col_name} responses ({unique_categories} categories)")
        elif unique_categories < 3:
            insights['recommendations'].append(f"📝 Consider expanding {col_name} options for better insights")
    
    # Source analysis if available
    source_keys = [k for k in analysis_results.keys() if 'source' in k.lower() and 'analysis' in k]
    for source_key in source_keys:
        sources = analysis_results[source_key]['distribution']
        top_source = max(sources.items(), key=lambda x: x[1])
        insights['data_insights'].append(f"📱 Primary response source: {top_source[0]} ({top_source[1]} responses)")
    
    # Demographics insights
    if 'demographics' in analysis_results:
        demo_data = analysis_results['demographics']
        if 'age_stats' in demo_data:
            avg_age = demo_data['age_stats']['mean']
            insights['key_findings'].append(f"Average respondent age: {avg_age:.1f} years")
            
            if 'age_groups' in demo_data:
                age_groups = demo_data['age_groups']
                dominant_group = max(age_groups.items(), key=lambda x: x[1])
                insights['data_insights'].append(f"👥 Dominant age group: {dominant_group[0]} ({dominant_group[1]} responses)")
    
    # Overall performance assessment
    if insights['performance_metrics']:
        avg_performance = sum(insights['performance_metrics'].values()) / len(insights['performance_metrics'])
        if avg_performance >= 80:
            insights['key_findings'].append("🎉 Overall strong performance across metrics")
        elif avg_performance >= 60:
            insights['key_findings'].append("📊 Moderate performance with room for improvement")
        else:
            insights['key_findings'].append("🔧 Multiple areas need attention for improvement")
    
    insights['summary_stats'] = {
        'total_insights': len(insights['key_findings']),
        'total_recommendations': len(insights['recommendations']),
        'total_data_insights': len(insights['data_insights']),
        'performance_metrics_count': len(insights['performance_metrics']),
        'analysis_confidence': 'High' if completeness > 85 else 'Medium' if completeness > 70 else 'Low'
    }
    
    print("✅ Insights generated!")
    return insights

def create_quick_report(cleaning_metadata, analysis_results, insights, output_file):
    """Generate a comprehensive HTML report"""
    print("📄 Creating comprehensive report...")
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Integrated Survey Analytics Report</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: #f5f7fa; }}
            .container {{ max-width: 1200px; margin: 0 auto; background: white; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 10px 10px 0 0; }}
            .header h1 {{ margin: 0; font-size: 2.5em; }}
            .header p {{ margin: 10px 0 0 0; opacity: 0.9; }}
            .content {{ padding: 30px; }}
            .section {{ margin-bottom: 40px; }}
            .section h2 {{ color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
            .metric-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 20px 0; }}
            .metric-card {{ background: #f8f9fa; border-left: 4px solid #3498db; padding: 20px; border-radius: 5px; }}
            .metric-value {{ font-size: 2em; font-weight: bold; color: #2c3e50; }}
            .metric-label {{ color: #7f8c8d; margin-top: 5px; }}
            .insight-item {{ background: #e8f6f3; border-left: 4px solid #00d4aa; padding: 15px; margin: 15px 0; border-radius: 5px; }}
            .recommendation {{ background: #fff3cd; border-left: 4px solid #ffc107; padding: 15px; margin: 15px 0; border-radius: 5px; }}
            .data-table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
            .data-table th, .data-table td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            .data-table th {{ background: #f2f2f2; font-weight: bold; }}
            .status-good {{ color: #27ae60; font-weight: bold; }}
            .status-warning {{ color: #f39c12; font-weight: bold; }}
            .status-error {{ color: #e74c3c; font-weight: bold; }}
            .footer {{ text-align: center; margin-top: 40px; padding: 20px; border-top: 1px solid #eee; color: #7f8c8d; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🔍 Integrated Survey Analytics Report</h1>
                <p>Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
                <p>Comprehensive analysis of survey data with cleaning, analysis, and insights</p>
            </div>
            
            <div class="content">
                <div class="section">
                    <h2>📋 Executive Summary</h2>
                    <div class="metric-grid">
                        <div class="metric-card">
                            <div class="metric-value">{analysis_results['total_responses']:,}</div>
                            <div class="metric-label">Total Responses</div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-value">{analysis_results['data_quality']['completeness']:.1f}%</div>
                            <div class="metric-label">Data Completeness</div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-value">{insights['summary_stats']['total_insights']}</div>
                            <div class="metric-label">Key Insights</div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-value">{insights['summary_stats']['analysis_confidence']}</div>
                            <div class="metric-label">Analysis Confidence</div>
                        </div>
                    </div>
                </div>

                <div class="section">
                    <h2>🧹 Data Cleaning Summary</h2>
                    <p>Original responses: <strong>{cleaning_metadata['original_count']:,}</strong></p>
                    <p>Final responses: <strong>{cleaning_metadata['cleaned_count']:,}</strong></p>
                    <p>Duplicates removed: <strong>{cleaning_metadata.get('duplicates_removed', 0):,}</strong></p>
                    <p>Cleaning completed: <span class="status-good">✅ Success</span></p>
                </div>

                <div class="section">
                    <h2>📊 Analysis Results</h2>
                    
                    {generate_satisfaction_section(analysis_results) if 'satisfaction_analysis' in analysis_results else ''}
                    
                    {generate_rating_section(analysis_results) if 'rating_analysis' in analysis_results else ''}
                    
                    {generate_demographics_section(analysis_results) if 'demographics' in analysis_results else ''}
                    
                    {generate_category_section(analysis_results) if 'category_analysis' in analysis_results else ''}
                </div>

                <div class="section">
                    <h2>💡 Key Insights</h2>
                    {generate_insights_html(insights['key_findings'])}
                </div>

                {generate_data_insights_section(insights) if insights.get('data_insights') else ''}

                <div class="section">
                    <h2>🎯 Recommendations</h2>
                    {generate_recommendations_html(insights['recommendations'])}
                </div>

                {generate_performance_metrics_section(insights) if insights.get('performance_metrics') else ''}

                <div class="section">
                    <h2>📈 Data Quality Assessment</h2>
                    <table class="data-table">
                        <tr><th>Column</th><th>Missing Values</th><th>Status</th></tr>
                        {generate_quality_table(analysis_results['data_quality']['missing_data_by_column'])}
                    </table>
                </div>
            </div>
            
            <div class="footer">
                <p>Report generated by Integrated Survey Analytics System</p>
                <p>Powered by AI-driven data cleaning, statistical analysis, and insight generation</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Report saved to: {output_file}")

def generate_satisfaction_section(results):
    """Generate satisfaction analysis HTML section"""
    satisfaction = results['satisfaction_analysis']
    dist_items = [f"<li><strong>{k}:</strong> {v} responses</li>" for k, v in satisfaction['distribution'].items()]
    return f"""
    <h3>😊 Satisfaction Analysis</h3>
    <p><strong>Most Common Response:</strong> {satisfaction['most_common']}</p>
    <p><strong>Distribution:</strong></p>
    <ul>{''.join(dist_items)}</ul>
    """

def generate_rating_section(results):
    """Generate rating analysis HTML section"""
    rating = results['rating_analysis']
    return f"""
    <h3>⭐ Rating Analysis</h3>
    <div class="metric-grid">
        <div class="metric-card">
            <div class="metric-value">{rating['mean']:.2f}</div>
            <div class="metric-label">Average Rating</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{rating['median']:.1f}</div>
            <div class="metric-label">Median Rating</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{rating['min']:.0f} - {rating['max']:.0f}</div>
            <div class="metric-label">Rating Range</div>
        </div>
    </div>
    """

def generate_demographics_section(results):
    """Generate demographics HTML section"""
    demo = results['demographics']
    age_items = [f"<li><strong>{k}:</strong> {v} people</li>" for k, v in demo['age_groups'].items()]
    return f"""
    <h3>👥 Demographics</h3>
    <p><strong>Average Age:</strong> {demo['age_stats']['mean']:.1f} years</p>
    <p><strong>Age Distribution:</strong></p>
    <ul>{''.join(age_items)}</ul>
    """

def generate_category_section(results):
    """Generate category analysis HTML section"""
    category = results['category_analysis']
    cat_items = [f"<li><strong>{k}:</strong> {v} responses</li>" for k, v in category['distribution'].items()]
    return f"""
    <h3>🏷️ Category Analysis</h3>
    <p><strong>Total Categories:</strong> {category['total_categories']}</p>
    <p><strong>Response Distribution:</strong></p>
    <ul>{''.join(cat_items)}</ul>
    """

def generate_insights_html(insights):
    """Generate insights HTML"""
    insight_items = [f'<div class="insight-item">💡 {insight}</div>' for insight in insights]
    return ''.join(insight_items) if insight_items else '<p>No specific insights generated.</p>'

def generate_recommendations_html(recommendations):
    """Generate recommendations HTML"""
    rec_items = [f'<div class="recommendation">🎯 {rec}</div>' for rec in recommendations]
    return ''.join(rec_items) if rec_items else '<p>No specific recommendations at this time.</p>'

def generate_data_insights_section(insights):
    """Generate data insights section HTML"""
    if not insights.get('data_insights'):
        return ''
    
    insight_items = [f'<div class="insight-item">📈 {insight}</div>' for insight in insights['data_insights']]
    return f'''
    <div class="section">
        <h2>📈 Data Insights</h2>
        {''.join(insight_items)}
    </div>
    '''

def generate_performance_metrics_section(insights):
    """Generate performance metrics section HTML"""
    if not insights.get('performance_metrics'):
        return ''
    
    metrics_rows = []
    for metric, score in insights['performance_metrics'].items():
        status_class = "status-good" if score >= 80 else "status-warning" if score >= 60 else "status-error"
        status = "Excellent" if score >= 80 else "Good" if score >= 60 else "Needs Improvement"
        metrics_rows.append(f'<tr><td>{metric}</td><td>{score:.1f}%</td><td class="{status_class}">{status}</td></tr>')
    
    return f'''
    <div class="section">
        <h2>📊 Performance Metrics</h2>
        <table class="data-table">
            <tr><th>Metric</th><th>Score</th><th>Status</th></tr>
            {''.join(metrics_rows)}
        </table>
    </div>
    '''

def generate_quality_table(missing_data):
    """Generate data quality table HTML"""
    rows = []
    for column, missing_count in missing_data.items():
        status = "Good" if missing_count == 0 else "Warning" if missing_count < 10 else "Needs Attention"
        status_class = "status-good" if status == "Good" else "status-warning" if status == "Warning" else "status-error"
        rows.append(f'<tr><td>{column}</td><td>{missing_count}</td><td class="{status_class}">{status}</td></tr>')
    return ''.join(rows)

def run_integrated_system(input_file):
    """Run the complete integrated system"""
    print("🚀 Starting Integrated Survey Analytics System")
    print("=" * 60)
    
    # Step 1: Data Cleaning
    cleaned_data, cleaning_metadata = quick_data_cleaning(input_file)
    
    # Step 2: Analysis
    analysis_results = quick_analysis(cleaned_data)
    
    # Step 3: Insights Generation
    insights = generate_quick_insights(analysis_results)
    
    # Step 4: Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save cleaned data
    cleaned_data_file = f"cleaned_data_{timestamp}.csv"
    cleaned_data.to_csv(cleaned_data_file, index=False)
    print(f"✅ Cleaned data saved to: {cleaned_data_file}")
    
    # Save analysis results
    results_file = f"analysis_results_{timestamp}.json"
    with open(results_file, 'w') as f:
        json.dump({
            'cleaning_metadata': cleaning_metadata,
            'analysis_results': analysis_results,
            'insights': insights
        }, f, indent=2, default=str)
    print(f"✅ Analysis results saved to: {results_file}")
    
    # Generate comprehensive report
    report_file = f"integrated_report_{timestamp}.html"
    create_quick_report(cleaning_metadata, analysis_results, insights, report_file)
    
    print("\n" + "=" * 60)
    print("🎉 Integrated Analysis Complete!")
    print(f"\nGenerated Files:")
    print(f"📊 Cleaned Data: {cleaned_data_file}")
    print(f"📈 Analysis Results: {results_file}")
    print(f"📄 Comprehensive Report: {report_file}")
    
    # Open report
    os.system(f'start {report_file}')
    
    return {
        'cleaned_data_file': cleaned_data_file,
        'results_file': results_file,
        'report_file': report_file,
        'summary': {
            'total_responses': analysis_results['total_responses'],
            'data_completeness': analysis_results['data_quality']['completeness'],
            'insights_count': len(insights['key_findings']),
            'recommendations_count': len(insights['recommendations'])
        }
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python quick_integrated_run.py <input_csv_file>")
        print("\nAvailable sample files:")
        for file in Path(".").glob("*.csv"):
            print(f"  - {file.name}")
    else:
        input_file = sys.argv[1]
        if not os.path.exists(input_file):
            print(f"❌ Error: File '{input_file}' not found")
            sys.exit(1)
        
        try:
            results = run_integrated_system(input_file)
            print(f"\n✨ Success! Check the generated report for complete results.")
        except Exception as e:
            print(f"❌ Error during processing: {e}")
            import traceback
            traceback.print_exc()