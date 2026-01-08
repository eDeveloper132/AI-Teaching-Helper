import sys
import os
sys.path.insert(0, os.path.abspath('.'))

# Temporarily mock MongoDB to test route registration
import unittest.mock
from unittest.mock import MagicMock

# Mock the mongo instance before importing
with unittest.mock.patch('app.mongo') as mock_mongo:
    # Set up the mock
    mock_db = MagicMock()
    mock_mongo.db = mock_db
    
    try:
        from app import create_app
        print('Successfully imported create_app')
        
        app = create_app()
        print('Successfully created app instance')
        
        # Print all registered routes
        print('\nRegistered routes:')
        for rule in app.url_map.iter_rules():
            print(f'  {rule.rule} -> {rule.endpoint}')
        
        print('\nTesting if performance route exists...')
        perf_routes = [str(rule) for rule in app.url_map.iter_rules() if 'performance' in str(rule)]
        if perf_routes:
            print(f'Performance-related routes: {perf_routes}')
        else:
            print('No performance-related routes found')
            
    except Exception as e:
        print(f'Error: {e}')
        import traceback
        traceback.print_exc()