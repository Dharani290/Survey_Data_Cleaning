#!/usr/bin/env python3
"""
File Format Converter - Convert between different data formats
Handles JSON, CSV, Excel files for survey data processing
"""

import pandas as pd
import json
import sys
import os
from pathlib import Path

def json_to_csv(json_file, output_csv=None):
    """Convert JSON file to CSV"""
    print(f"🔄 Converting JSON to CSV: {json_file}")
    
    try:
        # Read JSON with multiple encoding attempts
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        json_data = None
        
        for encoding in encodings:
            try:
                with open(json_file, 'r', encoding=encoding) as f:
                    json_data = json.load(f)
                print(f"✅ Successfully loaded JSON with {encoding} encoding")
                break
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
        
        if json_data is None:
            print("❌ Unable to read JSON file with any supported encoding")
            return None
        
        # Convert to DataFrame
        if isinstance(json_data, list):
            df = pd.DataFrame(json_data)
        elif isinstance(json_data, dict):
            if 'data' in json_data:
                df = pd.DataFrame(json_data['data'])
            elif 'responses' in json_data:
                df = pd.DataFrame(json_data['responses'])
            elif 'results' in json_data:
                df = pd.DataFrame(json_data['results'])
            else:
                # Flatten the dictionary
                df = pd.json_normalize(json_data)
        else:
            print("❌ Unsupported JSON structure")
            return None
        
        # Generate output filename if not provided
        if output_csv is None:
            base_name = Path(json_file).stem
            output_csv = f"{base_name}_converted.csv"
        
        # Save to CSV
        df.to_csv(output_csv, index=False, encoding='utf-8')
        print(f"✅ Converted to CSV: {output_csv}")
        print(f"📊 Data shape: {df.shape[0]} rows, {df.shape[1]} columns")
        
        return output_csv
        
    except Exception as e:
        print(f"❌ Error converting JSON to CSV: {e}")
        return None

def csv_to_json(csv_file, output_json=None):
    """Convert CSV file to JSON"""
    print(f"🔄 Converting CSV to JSON: {csv_file}")
    
    try:
        # Read CSV with multiple encoding attempts
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(csv_file, encoding=encoding)
                print(f"✅ Successfully loaded CSV with {encoding} encoding")
                break
            except UnicodeDecodeError:
                continue
        
        if df is None:
            print("❌ Unable to read CSV file with any supported encoding")
            return None
        
        # Generate output filename if not provided
        if output_json is None:
            base_name = Path(csv_file).stem
            output_json = f"{base_name}_converted.json"
        
        # Convert to JSON
        json_data = df.to_dict('records')
        
        # Save to JSON
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Converted to JSON: {output_json}")
        print(f"📊 Data shape: {df.shape[0]} rows, {df.shape[1]} columns")
        
        return output_json
        
    except Exception as e:
        print(f"❌ Error converting CSV to JSON: {e}")
        return None

def excel_to_csv(excel_file, output_csv=None):
    """Convert Excel file to CSV"""
    print(f"🔄 Converting Excel to CSV: {excel_file}")
    
    try:
        # Read Excel file
        df = pd.read_excel(excel_file)
        
        # Generate output filename if not provided
        if output_csv is None:
            base_name = Path(excel_file).stem
            output_csv = f"{base_name}_converted.csv"
        
        # Save to CSV
        df.to_csv(output_csv, index=False, encoding='utf-8')
        print(f"✅ Converted to CSV: {output_csv}")
        print(f"📊 Data shape: {df.shape[0]} rows, {df.shape[1]} columns")
        
        return output_csv
        
    except Exception as e:
        print(f"❌ Error converting Excel to CSV: {e}")
        return None

def auto_detect_and_convert(input_file, output_format='csv'):
    """Auto-detect file format and convert"""
    input_path = Path(input_file)
    extension = input_path.suffix.lower()
    base_name = input_path.stem
    
    print(f"🔍 Auto-detecting format for: {input_file}")
    print(f"📁 Detected extension: {extension}")
    
    if extension == '.json':
        if output_format == 'csv':
            return json_to_csv(input_file, f"{base_name}_from_json.csv")
    elif extension in ['.csv', '.txt']:
        if output_format == 'json':
            return csv_to_json(input_file, f"{base_name}_from_csv.json")
    elif extension in ['.xlsx', '.xls']:
        if output_format == 'csv':
            return excel_to_csv(input_file, f"{base_name}_from_excel.csv")
        elif output_format == 'json':
            # Convert to CSV first, then to JSON
            temp_csv = excel_to_csv(input_file, f"{base_name}_temp.csv")
            if temp_csv:
                result = csv_to_json(temp_csv, f"{base_name}_from_excel.json")
                os.remove(temp_csv)  # Clean up temp file
                return result
    else:
        print(f"❌ Unsupported file format: {extension}")
        return None

def main():
    """Main function for command line usage"""
    if len(sys.argv) < 2:
        print("🛠️  File Format Converter for Survey Data")
        print("=" * 50)
        print("Usage:")
        print("  python file_converter.py <input_file> [output_format]")
        print("")
        print("Supported formats:")
        print("  📄 Input: JSON, CSV, Excel (.xlsx, .xls), TXT")
        print("  📄 Output: CSV, JSON")
        print("")
        print("Examples:")
        print("  python file_converter.py survey_data.json csv")
        print("  python file_converter.py survey_data.csv json")
        print("  python file_converter.py survey_data.xlsx csv")
        print("")
        print("Available files:")
        for file in Path(".").glob("*"):
            if file.suffix.lower() in ['.json', '.csv', '.xlsx', '.xls', '.txt']:
                print(f"  - {file.name}")
        return
    
    input_file = sys.argv[1]
    output_format = sys.argv[2] if len(sys.argv) > 2 else 'csv'
    
    if not os.path.exists(input_file):
        print(f"❌ File not found: {input_file}")
        return
    
    print("🚀 Starting File Conversion")
    print("=" * 40)
    
    result = auto_detect_and_convert(input_file, output_format)
    
    if result:
        print("\n🎉 Conversion Complete!")
        print(f"📂 Output file: {result}")
        print("\n💡 You can now use this file with the survey analytics system:")
        print(f"   python quick_integrated_run.py {result}")
    else:
        print("\n❌ Conversion failed!")

if __name__ == "__main__":
    main()