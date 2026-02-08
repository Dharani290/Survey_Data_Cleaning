#!/usr/bin/env python3
"""
Enhanced Survey Analytics Dashboard
Generates dynamic insights for any uploaded CSV file
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime
import io
import base64

st.set_page_config(
    page_title="Dynamic Survey Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

def clean_uploaded_data(df):
    """Clean uploaded survey data"""
    original_count = len(df)
    
    df_cleaned = df.dropna(how='all').copy()

    for col in df_cleaned.columns:
        col_lower = col.lower()
        
        if any(word in col_lower for word in ['satisfaction', 'happy', 'pleased']):
            df_cleaned[col] = df_cleaned[col].fillna('Unknown')
        
        elif any(word in col_lower for word in ['rating', 'score', 'recommend']):
            if df_cleaned[col].dtype in ['int64', 'float64']:
                median_val = df_cleaned[col].median()
                df_cleaned[col] = df_cleaned[col].fillna(median_val)
        
        elif any(word in col_lower for word in ['age', 'year']):
            if df_cleaned[col].dtype in ['int64', 'float64']:
                median_val = df_cleaned[col].median()
                df_cleaned[col] = df_cleaned[col].fillna(median_val)
    
    id_columns = [col for col in df_cleaned.columns if 'id' in col.lower()]
    if id_columns:
        df_cleaned = df_cleaned.drop_duplicates(subset=id_columns)
    
    cleaned_count = len(df_cleaned)
    
    return df_cleaned, {
        'original_count': original_count,
        'cleaned_count': cleaned_count,
        'duplicates_removed': original_count - cleaned_count
    }

def analyze_uploaded_data(df):
    """Perform comprehensive analysis on uploaded data"""
    analysis = {
        'timestamp': datetime.now().isoformat(),
        'total_responses': len(df),
        'columns': list(df.columns),
        'data_types': df.dtypes.astype(str).to_dict(),
        'missing_data': df.isnull().sum().to_dict(),
        'data_quality': {
            'completeness': (1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100
        }
    }
    
    for col in df.columns:
        col_lower = col.lower()
        col_data = df[col].dropna()
        
        if len(col_data) == 0:
            continue
            
        if any(word in col_lower for word in ['satisfaction', 'happy', 'pleased', 'content']):
            if col_data.dtype == 'object':
                analysis[f'{col}_analysis'] = {
                    'type': 'categorical_satisfaction',
                    'distribution': col_data.value_counts().to_dict(),
                    'most_common': col_data.mode().iloc[0] if not col_data.mode().empty else 'N/A',
                    'unique_values': col_data.nunique()
                }
        
        elif any(word in col_lower for word in ['rating', 'score', 'recommend', 'scale']):
            if col_data.dtype in ['int64', 'float64']:
                analysis[f'{col}_analysis'] = {
                    'type': 'numeric_rating',
                    'mean': float(col_data.mean()),
                    'median': float(col_data.median()),
                    'std': float(col_data.std()),
                    'min': float(col_data.min()),
                    'max': float(col_data.max()),
                    'distribution': col_data.value_counts().sort_index().to_dict()
                }
        
        elif any(word in col_lower for word in ['age', 'year', 'income', 'salary']):
            if col_data.dtype in ['int64', 'float64']:
                analysis[f'{col}_demographics'] = {
                    'type': 'numeric_demographic',
                    'mean': float(col_data.mean()),
                    'median': float(col_data.median()),
                    'min': float(col_data.min()),
                    'max': float(col_data.max()),
                    'quartiles': {
                        'Q1': float(col_data.quantile(0.25)),
                        'Q3': float(col_data.quantile(0.75))
                    }
                }
                
                if 'age' in col_lower:
                    analysis[f'{col}_demographics']['age_groups'] = {
                        '18-25': len(col_data[(col_data >= 18) & (col_data <= 25)]),
                        '26-35': len(col_data[(col_data >= 26) & (col_data <= 35)]),
                        '36-45': len(col_data[(col_data >= 36) & (col_data <= 45)]),
                        '46-55': len(col_data[(col_data >= 46) & (col_data <= 55)]),
                        '56+': len(col_data[col_data >= 56])
                    }
        
        elif col_data.dtype == 'object' and col_data.nunique() < 20:
            analysis[f'{col}_categorical'] = {
                'type': 'categorical',
                'distribution': col_data.value_counts().to_dict(),
                'unique_count': col_data.nunique(),
                'most_common': col_data.mode().iloc[0] if not col_data.mode().empty else 'N/A'
            }
        
        elif col_data.dtype == 'object' and col_data.nunique() > 20:
            text_lengths = col_data.astype(str).str.len()
            analysis[f'{col}_text'] = {
                'type': 'text_feedback',
                'total_responses': len(col_data),
                'avg_length': float(text_lengths.mean()),
                'median_length': float(text_lengths.median()),
                'longest_response': int(text_lengths.max()),
                'shortest_response': int(text_lengths.min())
            }
    
    return analysis

def generate_dynamic_insights(df, analysis):
    """Generate insights based on the actual data structure"""
    insights = {
        'timestamp': datetime.now().isoformat(),
        'key_findings': [],
        'recommendations': [],
        'data_insights': [],
        'performance_metrics': {}
    }
    
    total_responses = analysis['total_responses']
    completeness = analysis['data_quality']['completeness']
    
    insights['key_findings'].append(f"Analyzed {total_responses:,} survey responses")
    insights['key_findings'].append(f"Data completeness: {completeness:.1f}%")
    
    if completeness < 70:
        insights['recommendations'].append("⚠️ Low data completeness detected. Consider improving data collection processes")
    elif completeness > 95:
        insights['data_insights'].append("✅ Excellent data quality with minimal missing values")
    
    satisfaction_columns = [key for key in analysis.keys() if '_analysis' in key and 'satisfaction' in key.lower()]
    for sat_col in satisfaction_columns:
        sat_data = analysis[sat_col]
        if sat_data['type'] == 'categorical_satisfaction':
            most_common = sat_data['most_common']
            insights['key_findings'].append(f"Most common satisfaction level: {most_common}")
            
            dist = sat_data['distribution']
            positive_words = ['satisfied', 'happy', 'excellent', 'good', 'positive', 'very satisfied']
            negative_words = ['dissatisfied', 'unhappy', 'poor', 'bad', 'negative', 'very dissatisfied']
            
            positive_count = sum(count for response, count in dist.items() 
                               if any(pos_word in response.lower() for pos_word in positive_words))
            negative_count = sum(count for response, count in dist.items() 
                               if any(neg_word in response.lower() for neg_word in negative_words))
            
            if positive_count > negative_count:
                insights['data_insights'].append("😊 Overall sentiment is positive")
                insights['performance_metrics']['sentiment_ratio'] = positive_count / max(negative_count, 1)
            else:
                insights['recommendations'].append("📢 Focus on addressing negative feedback patterns")
    
    rating_columns = [key for key in analysis.keys() if '_analysis' in key and analysis[key].get('type') == 'numeric_rating']
    for rating_col in rating_columns:
        rating_data = analysis[rating_col]
        mean_rating = rating_data['mean']
        max_rating = rating_data['max']
        
        col_name = rating_col.replace('_analysis', '')
        insights['key_findings'].append(f"Average {col_name}: {mean_rating:.2f}/{max_rating}")
        
        rating_percentage = (mean_rating / max_rating) * 100
        if rating_percentage >= 80:
            insights['data_insights'].append(f"🌟 Strong performance in {col_name} ({rating_percentage:.1f}%)")
        elif rating_percentage >= 60:
            insights['recommendations'].append(f"📈 Opportunity to improve {col_name} (currently {rating_percentage:.1f}%)")
        else:
            insights['recommendations'].append(f"🚨 Urgent attention needed for {col_name} (only {rating_percentage:.1f}%)")
        
        insights['performance_metrics'][col_name] = rating_percentage
    
    demo_columns = [key for key in analysis.keys() if '_demographics' in key]
    for demo_col in demo_columns:
        demo_data = analysis[demo_col]
        col_name = demo_col.replace('_demographics', '')
        
        if 'age' in col_name.lower() and 'age_groups' in demo_data:
            age_groups = demo_data['age_groups']
            dominant_group = max(age_groups.items(), key=lambda x: x[1])
            insights['data_insights'].append(f"👥 Dominant age group: {dominant_group[0]} ({dominant_group[1]} responses)")
        
        mean_val = demo_data['mean']
        insights['key_findings'].append(f"Average {col_name}: {mean_val:.1f}")
    
    categorical_columns = [key for key in analysis.keys() if '_categorical' in key]
    for cat_col in categorical_columns:
        cat_data = analysis[cat_col]
        col_name = cat_col.replace('_categorical', '')
        
        most_common = cat_data['most_common']
        unique_count = cat_data['unique_count']
        
        insights['data_insights'].append(f"📊 Most common {col_name}: {most_common} ({unique_count} categories total)")
        
        if unique_count > 10:
            insights['data_insights'].append(f"🌈 High diversity in {col_name} responses")
        elif unique_count < 3:
            insights['recommendations'].append(f"📝 Consider expanding {col_name} options for better insights")
    
    text_columns = [key for key in analysis.keys() if '_text' in key]
    for text_col in text_columns:
        text_data = analysis[text_col]
        col_name = text_col.replace('_text', '')
        
        avg_length = text_data['avg_length']
        total_text_responses = text_data['total_responses']
        
        insights['data_insights'].append(f"💬 {total_text_responses} text responses in {col_name}")
        
        if avg_length > 100:
            insights['data_insights'].append(f"📝 Detailed feedback provided (avg {avg_length:.0f} characters)")
        elif avg_length < 20:
            insights['recommendations'].append(f"💡 Encourage more detailed feedback in {col_name}")
    
    if insights['performance_metrics']:
        avg_performance = sum(insights['performance_metrics'].values()) / len(insights['performance_metrics'])
        if avg_performance >= 80:
            insights['key_findings'].append("🎉 Overall strong performance across metrics")
        elif avg_performance >= 60:
            insights['key_findings'].append("📊 Moderate performance with room for improvement")
        else:
            insights['key_findings'].append("🔧 Multiple areas need attention for improvement")
    
    return insights

def create_visualizations(df, analysis):
    """Create dynamic visualizations based on data structure"""
    visualizations = {}
    
    numeric_columns = [col for col in df.columns if df[col].dtype in ['int64', 'float64']]
    categorical_columns = [col for col in df.columns if df[col].dtype == 'object' and df[col].nunique() < 15]
    
    rating_columns = [col for col in numeric_columns if any(word in col.lower() for word in ['rating', 'score', 'recommend'])]
    if rating_columns:
        for col in rating_columns[:3]:  
            fig = px.histogram(df, x=col, title=f'Distribution of {col}', 
                             color_discrete_sequence=['#3498db'])
            fig.update_layout(showlegend=False)
            visualizations[f'{col}_distribution'] = fig
    
    satisfaction_columns = [col for col in categorical_columns if any(word in col.lower() for word in ['satisfaction', 'happy'])]
    if satisfaction_columns:
        for col in satisfaction_columns[:2]:  
            value_counts = df[col].value_counts()
            fig = px.pie(values=value_counts.values, names=value_counts.index,
                        title=f'{col} Distribution')
            visualizations[f'{col}_pie'] = fig
    
    age_columns = [col for col in numeric_columns if 'age' in col.lower()]
    if age_columns:
        col = age_columns[0]
        fig = px.box(df, y=col, title=f'{col} Distribution')
        visualizations[f'{col}_box'] = fig
    
    category_columns = [col for col in categorical_columns if any(word in col.lower() for word in ['category', 'type', 'source'])]
    if category_columns:
        for col in category_columns[:2]:
            value_counts = df[col].value_counts().head(10)  
            fig = px.bar(x=value_counts.index, y=value_counts.values,
                        title=f'Top {col} Categories')
            fig.update_xaxis(title=col)
            fig.update_yaxis(title='Count')
            visualizations[f'{col}_bar'] = fig
    
    if len(numeric_columns) >= 2:
        corr_matrix = df[numeric_columns].corr()
        fig = px.imshow(corr_matrix, text_auto=True, aspect="auto",
                       title="Correlation Matrix")
        visualizations['correlation_heatmap'] = fig
    
    return visualizations

def download_report(insights, analysis, filename_prefix="survey_analysis"):
    """Create downloadable report"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    report_data = {
        'timestamp': timestamp,
        'insights': insights,
        'analysis_summary': {
            'total_responses': analysis['total_responses'],
            'data_completeness': analysis['data_quality']['completeness'],
            'columns_analyzed': len(analysis['columns'])
        }
    }
    
    json_str = json.dumps(report_data, indent=2, default=str)
    b64 = base64.b64encode(json_str.encode()).decode()
    href = f'<a href="data:application/json;base64,{b64}" download="{filename_prefix}_{timestamp}.json">📥 Download JSON Report</a>'
    
    return href

def main():
    """Main dashboard application"""
    st.title("🚀 Dynamic Survey Analytics Dashboard")
    st.markdown("### Upload any CSV file to get instant insights!")
    st.markdown("---")
    
    uploaded_file = st.file_uploader(
        "Choose your survey data file",
        type=['csv', 'json', 'xlsx', 'xls', 'txt'],
        help="Upload CSV, JSON, Excel, or text files with survey data"
    )
    
    if uploaded_file is not None:
        try:
            file_extension = uploaded_file.name.lower().split('.')[-1]
            
            if file_extension == 'json':
                import json
                try:
                    content = uploaded_file.read().decode('utf-8')
                    json_data = json.loads(content)
                    if isinstance(json_data, list):
                        df = pd.DataFrame(json_data)
                    elif isinstance(json_data, dict):
                        if 'data' in json_data:
                            df = pd.DataFrame(json_data['data'])
                        else:
                            df = pd.DataFrame([json_data])
                    else:
                        st.error("Unsupported JSON structure. Please ensure your JSON contains an array of objects or a data field.")
                        return
                        
                except UnicodeDecodeError:
                    st.error("Unable to decode the JSON file. Please check the file encoding.")
                    return
                except json.JSONDecodeError as e:
                    st.error(f"Invalid JSON format: {e}")
                    return
                    
            elif file_extension in ['csv', 'txt']:
                encodings_to_try = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
                df = None
                
                for encoding in encodings_to_try:
                    try:
                        uploaded_file.seek(0)  
                        df = pd.read_csv(uploaded_file, encoding=encoding)
                        st.info(f"Successfully loaded with {encoding} encoding")
                        break
                    except UnicodeDecodeError:
                        continue
                    except Exception as e:
                        continue
                
                if df is None:
                    st.error("Unable to read the CSV file with any supported encoding. Please check your file format.")
                    return
                    
            elif file_extension in ['xlsx', 'xls']:
                try:
                    df = pd.read_excel(uploaded_file)
                except Exception as e:
                    st.error(f"Error reading Excel file: {e}")
                    return
            else:
                st.error(f"Unsupported file type: {file_extension}. Please upload CSV, JSON, or Excel files.")
                return

            st.success(f"✅ Successfully loaded {len(df)} rows and {len(df.columns)} columns")
            
            with st.expander("📋 Data Preview", expanded=False):
                st.dataframe(df.head(10))
                st.write(f"**Columns:** {', '.join(df.columns)}")
            
            with st.spinner("🧹 Cleaning data..."):
                cleaned_df, cleaning_metadata = clean_uploaded_data(df)
            
            st.info(f"🧹 Data cleaned: {cleaning_metadata['original_count']} → {cleaning_metadata['cleaned_count']} rows")
            
            with st.spinner("📊 Analyzing data..."):
                analysis = analyze_uploaded_data(cleaned_df)
  
            with st.spinner("💡 Generating insights..."):
                insights = generate_dynamic_insights(cleaned_df, analysis)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Responses", f"{analysis['total_responses']:,}")
                st.metric("Data Completeness", f"{analysis['data_quality']['completeness']:.1f}%")
            
            with col2:
                st.metric("Key Findings", len(insights['key_findings']))
                st.metric("Recommendations", len(insights['recommendations']))
            
            st.markdown("## 🔍 Key Findings")
            for finding in insights['key_findings']:
                st.write(f"• {finding}")
            
            if insights['data_insights']:
                st.markdown("## 📈 Data Insights")
                for insight in insights['data_insights']:
                    st.write(f"• {insight}")
            
            if insights['recommendations']:
                st.markdown("## 🎯 Recommendations")
                for rec in insights['recommendations']:
                    st.write(f"• {rec}")
            
            if insights['performance_metrics']:
                st.markdown("## 📊 Performance Metrics")
                metrics_df = pd.DataFrame([
                    {'Metric': k, 'Score': f"{v:.1f}%"} 
                    for k, v in insights['performance_metrics'].items()
                ])
                st.dataframe(metrics_df, use_container_width=True)
            
            st.markdown("## 📈 Visualizations")
            with st.spinner("Creating visualizations..."):
                visualizations = create_visualizations(cleaned_df, analysis)
            
            if visualizations:
                viz_tabs = st.tabs(list(visualizations.keys())[:5])  
                for i, (viz_name, fig) in enumerate(list(visualizations.items())[:5]):
                    with viz_tabs[i]:
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("📊 No suitable visualizations could be generated for this data structure")
            
            st.markdown("## 📥 Download Results")
            col1, col2 = st.columns(2)
            
            with col1:
                csv = cleaned_df.to_csv(index=False)
                st.download_button(
                    label="📊 Download Cleaned Data (CSV)",
                    data=csv,
                    file_name=f"cleaned_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
            
            with col2:
                report_href = download_report(insights, analysis, uploaded_file.name.replace('.csv', ''))
                st.markdown(report_href, unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
            st.exception(e)
    
    else:
        st.info("👆 Please upload a CSV file to begin analysis")
        st.markdown("### 📋 Expected CSV Format")
        example_df = pd.DataFrame({
            'response_id': [1, 2, 3],
            'age': [25, 34, 45],
            'satisfaction': ['Satisfied', 'Very Satisfied', 'Neutral'],
            'rating': [4, 5, 3],
            'category': ['Product', 'Service', 'Support'],
            'feedback': ['Good product', 'Excellent service', 'Could be better']
        })
        st.dataframe(example_df)

if __name__ == "__main__":
    main()