#!/usr/bin/env python3
"""
Integration Test Suite for Integrated Survey Data Analytics System

Tests the complete pipeline and individual components to ensure proper integration.
"""

import os
import sys
import pandas as pd
import numpy as np
import json
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
import unittest
import logging

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from integrated_survey_system import IntegratedSurveySystem


class TestIntegratedSurveySystem(unittest.TestCase):
    """Test suite for the integrated survey system."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment."""
        cls.test_dir = Path(tempfile.mkdtemp(prefix="survey_test_"))
        cls.sample_data_file = cls.test_dir / "sample_survey.csv"
        cls.config_file = cls.test_dir / "test_config.json"
        
        # Create sample survey data
        cls.create_sample_data()
        
        # Create test configuration
        cls.create_test_config()
        
        print(f"Test environment created at: {cls.test_dir}")
    
    @classmethod
    def tearDownClass(cls):
        """Clean up test environment."""
        if cls.test_dir.exists():
            shutil.rmtree(cls.test_dir)
        print("Test environment cleaned up")
    
    @classmethod
    def create_sample_data(cls):
        """Create sample survey data for testing."""
        np.random.seed(42)
        n_responses = 100
        
        # Generate realistic survey data with some issues for cleaning
        data = {
            'response_id': range(1, n_responses + 1),
            'timestamp': [datetime.now().strftime('%Y-%m-%d %H:%M:%S') for _ in range(n_responses)],
            'age': np.random.choice([np.nan, *np.random.normal(35, 12, 95).astype(int)], n_responses),
            'gender': np.random.choice(['Male', 'Female', 'Other', np.nan], n_responses, p=[0.45, 0.45, 0.05, 0.05]),
            'education': np.random.choice(['High School', 'Bachelor', 'Master', 'PhD', np.nan], n_responses, p=[0.3, 0.4, 0.25, 0.04, 0.01]),
            'income': np.random.choice([np.nan, *np.random.uniform(20000, 150000, 95)], n_responses),
            'satisfaction_overall': np.random.uniform(1, 5, n_responses),
            'satisfaction_product': np.random.uniform(1, 5, n_responses),
            'satisfaction_service': np.random.uniform(1, 5, n_responses),
            'likelihood_recommend': np.random.uniform(1, 10, n_responses),
            'feedback_text': [
                f"This is feedback response {i}. " + 
                np.random.choice(['Great service!', 'Could be better.', 'Excellent product!', 'Average experience.'])
                for i in range(1, n_responses + 1)
            ]
        }
        
        # Add some duplicate rows for testing
        df = pd.DataFrame(data)
        duplicate_rows = df.sample(5).copy()
        df = pd.concat([df, duplicate_rows], ignore_index=True)
        
        # Add some outliers
        df.loc[df.sample(3).index, 'age'] = [200, 300, 500]  # Age outliers
        df.loc[df.sample(2).index, 'income'] = [1000000, 2000000]  # Income outliers
        
        # Save sample data
        df.to_csv(cls.sample_data_file, index=False)
        print(f"Sample data created: {cls.sample_data_file} ({len(df)} rows)")
    
    @classmethod
    def create_test_config(cls):
        """Create test configuration."""
        config = {
            "system": {
                "output_base_dir": str(cls.test_dir / "test_outputs"),
                "log_level": "DEBUG",
                "preserve_intermediate_files": True
            },
            "cleaning": {
                "audit_only": False,
                "similarity_threshold": 0.80,
                "duplicate_threshold": 0.95
            },
            "analysis": {
                "n_topics": 3,
                "n_keywords": 5,
                "sentiment_threshold": 0.1
            },
            "insights": {
                "output_formats": ["html"],
                "dashboard_port": 8502,
                "visualization_dpi": 150
            }
        }
        
        with open(cls.config_file, 'w') as f:
            json.dump(config, f, indent=2)
    
    def setUp(self):
        """Set up each test."""
        # Load test configuration
        with open(self.config_file, 'r') as f:
            self.config = json.load(f)
        
        # Initialize system for each test
        self.system = IntegratedSurveySystem(self.config)
    
    def test_system_initialization(self):
        """Test system initialization."""
        self.assertIsNotNone(self.system)
        self.assertEqual(self.system.config, self.config)
        self.assertIsNotNone(self.system.session_id)
        self.assertTrue(self.system.dirs['base'].exists())
        self.assertTrue(self.system.dirs['session'].exists())
    
    def test_data_cleaning_module(self):
        """Test data cleaning module integration."""
        input_files = [str(self.sample_data_file)]
        
        # Run data cleaning
        cleaned_data_path, cleaning_metadata = self.system.run_data_cleaning(input_files)
        
        # Verify outputs
        self.assertTrue(os.path.exists(cleaned_data_path))
        self.assertIn('total_corrections', cleaning_metadata)
        self.assertIn('dataset_shape', cleaning_metadata)
        
        # Verify cleaned data
        cleaned_df = pd.read_csv(cleaned_data_path)
        self.assertGreater(len(cleaned_df), 0)
        
        print(f"✅ Data cleaning test passed: {cleaning_metadata['total_corrections']} corrections made")
    
    def test_data_analysis_module(self):
        """Test data analysis module integration."""
        # First clean the data
        input_files = [str(self.sample_data_file)]
        cleaned_data_path, _ = self.system.run_data_cleaning(input_files)
        
        # Run analysis
        analysis_results = self.system.run_data_analysis(cleaned_data_path)
        
        # Verify results
        self.assertIn('dataset_info', analysis_results)
        self.assertIn('statistical_summary', analysis_results)
        self.assertIn('sentiment_analysis', analysis_results)
        self.assertIn('topic_extraction', analysis_results)
        
        # Verify analysis outputs directory exists
        self.assertTrue(self.system.dirs['analysis_output'].exists())
        
        print(f"✅ Data analysis test passed: {len(analysis_results)} result categories")
    
    def test_insight_generation_module(self):
        """Test insight generation module integration."""
        # Run cleaning and analysis first
        input_files = [str(self.sample_data_file)]
        cleaned_data_path, _ = self.system.run_data_cleaning(input_files)
        analysis_results = self.system.run_data_analysis(cleaned_data_path)
        
        # Run insight generation (without dashboard for testing)
        insight_outputs = self.system.run_insight_generation(
            cleaned_data_path, 
            analysis_results, 
            generate_dashboard=False
        )
        
        # Verify outputs
        self.assertIn('session_id', insight_outputs)
        self.assertIn('outputs', insight_outputs)
        
        # Verify insights directory exists
        self.assertTrue(self.system.dirs['insights'].exists())
        
        print(f"✅ Insight generation test passed")
    
    def test_complete_pipeline(self):
        """Test complete integrated pipeline."""
        input_files = [str(self.sample_data_file)]
        
        # Run complete pipeline
        results = self.system.run_complete_pipeline(
            input_files=input_files,
            generate_dashboard=False  # Skip dashboard for testing
        )
        
        # Verify results structure
        self.assertIn('session_id', results)
        self.assertIn('status', results)
        self.assertIn('outputs', results)
        self.assertIn('statistics', results)
        
        # Verify all outputs exist
        self.assertTrue(Path(results['outputs']['session_directory']).exists())
        self.assertTrue(Path(results['outputs']['results_file']).exists())
        
        # Verify no critical errors
        if results['statistics']['total_errors'] > 0:
            print(f"⚠️  Pipeline completed with {results['statistics']['total_errors']} errors")
            for error in results['errors']:
                print(f"   - {error['stage']}: {error['error']}")
        
        self.assertEqual(results['status'], 'completed')
        
        print(f"✅ Complete pipeline test passed")
        print(f"   Session: {results['session_id']}")
        print(f"   Corrections: {results['statistics']['total_corrections']}")
        print(f"   Dataset shape: {results['statistics']['dataset_shape']}")
    
    def test_partial_pipeline_from_analysis(self):
        """Test partial pipeline starting from analysis stage."""
        # First create cleaned data
        input_files = [str(self.sample_data_file)]
        cleaned_data_path, _ = self.system.run_data_cleaning(input_files)
        
        # Test partial pipeline from analysis
        results = self.system.run_partial_pipeline(
            start_stage='analysis',
            input_data=cleaned_data_path
        )
        
        self.assertIn('session_id', results)
        self.assertEqual(results['status'], 'completed')
        
        print(f"✅ Partial pipeline (analysis) test passed")
    
    def test_partial_pipeline_from_insights(self):
        """Test partial pipeline starting from insights stage."""
        # First create cleaned data
        input_files = [str(self.sample_data_file)]
        cleaned_data_path, _ = self.system.run_data_cleaning(input_files)
        
        # Test partial pipeline from insights
        results = self.system.run_partial_pipeline(
            start_stage='insights',
            input_data=cleaned_data_path
        )
        
        self.assertIn('session_id', results)
        self.assertEqual(results['status'], 'completed')
        
        print(f"✅ Partial pipeline (insights) test passed")
    
    def test_error_handling(self):
        """Test error handling with invalid inputs."""
        # Test with non-existent file
        with self.assertRaises(Exception):
            self.system.run_data_cleaning(["/nonexistent/file.csv"])
        
        # Test with invalid stage
        with self.assertRaises(ValueError):
            self.system.run_partial_pipeline(start_stage='invalid_stage')
        
        print(f"✅ Error handling test passed")
    
    def test_configuration_validation(self):
        """Test configuration validation and defaults."""
        # Test with minimal config
        minimal_config = {"system": {"output_base_dir": str(self.test_dir / "minimal_test")}}
        system = IntegratedSurveySystem(minimal_config)
        
        self.assertIsNotNone(system.config)
        self.assertIn('cleaning', system.config)
        self.assertIn('analysis', system.config)
        self.assertIn('insights', system.config)
        
        print(f"✅ Configuration validation test passed")


def run_integration_tests():
    """Run all integration tests."""
    print("="*60)
    print("INTEGRATED SURVEY SYSTEM - INTEGRATION TESTS")
    print("="*60)
    
    # Configure logging for tests
    logging.basicConfig(level=logging.WARNING)  # Reduce log noise during tests
    
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromTestCase(TestIntegratedSurveySystem)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*60)
    if result.wasSuccessful():
        print("🎉 ALL INTEGRATION TESTS PASSED!")
    else:
        print(f"❌ {len(result.failures)} TEST(S) FAILED")
        for test, traceback in result.failures:
            print(f"   - {test}: {traceback}")
        
        if result.errors:
            print(f"❌ {len(result.errors)} ERROR(S) OCCURRED")
            for test, traceback in result.errors:
                print(f"   - {test}: {traceback}")
    
    print("="*60)
    
    return result.wasSuccessful()


def run_performance_test():
    """Run basic performance test with larger dataset."""
    print("\n" + "="*60)
    print("PERFORMANCE TEST")
    print("="*60)
    
    # Create larger dataset
    test_dir = Path(tempfile.mkdtemp(prefix="perf_test_"))
    large_data_file = test_dir / "large_survey.csv"
    
    try:
        # Generate larger dataset
        np.random.seed(42)
        n_responses = 1000  # Larger dataset
        
        data = {
            'response_id': range(1, n_responses + 1),
            'age': np.random.normal(35, 12, n_responses).astype(int),
            'gender': np.random.choice(['Male', 'Female', 'Other'], n_responses),
            'satisfaction': np.random.uniform(1, 5, n_responses),
            'feedback': [f"Feedback response {i}" for i in range(n_responses)]
        }
        
        df = pd.DataFrame(data)
        df.to_csv(large_data_file, index=False)
        
        # Run performance test
        config = {
            "system": {"output_base_dir": str(test_dir / "perf_outputs")},
            "cleaning": {"similarity_threshold": 0.8},
            "analysis": {"n_topics": 3},
            "insights": {"output_formats": ["html"]}
        }
        
        system = IntegratedSurveySystem(config)
        
        start_time = datetime.now()
        results = system.run_complete_pipeline(
            input_files=[str(large_data_file)],
            generate_dashboard=False
        )
        end_time = datetime.now()
        
        duration = (end_time - start_time).total_seconds()
        
        print(f"✅ Performance test completed")
        print(f"   Dataset size: {n_responses:,} rows")
        print(f"   Processing time: {duration:.2f} seconds")
        print(f"   Rate: {n_responses/duration:.1f} rows/second")
        
        # Cleanup
        shutil.rmtree(test_dir)
        
        return True
        
    except Exception as e:
        print(f"❌ Performance test failed: {str(e)}")
        if test_dir.exists():
            shutil.rmtree(test_dir)
        return False


if __name__ == "__main__":
    # Run integration tests
    tests_passed = run_integration_tests()
    
    # Run performance test if integration tests passed
    if tests_passed:
        perf_passed = run_performance_test()
    else:
        perf_passed = False
    
    # Exit with appropriate code
    if tests_passed and perf_passed:
        print("\n🎉 All tests completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Some tests failed!")
        sys.exit(1)