#!/usr/bin/env python3
"""Test script to verify the performance route is working"""

import sys
import os
sys.path.insert(0, os.path.abspath('.'))

try:
    from app import create_app
    print("Successfully imported create_app")
    
    app = create_app()
    print("Successfully created app instance")
    
    # Print all registered routes
    print("\nRegistered routes:")
    for rule in app.url_map.iter_rules():
        print(f"  {rule.rule} -> {rule.endpoint}")
    
    print("\nTesting if performance route exists...")
    if '/api/performance/academic' in [str(rule) for rule in app.url_map.iter_rules()]:
        print("✓ Performance route is registered")
    else:
        print("✗ Performance route is NOT registered")
        
    # Check specifically for performance routes
    perf_routes = [str(rule) for rule in app.url_map.iter_rules() if 'performance' in str(rule)]
    if perf_routes:
        print(f"Performance-related routes: {perf_routes}")
    else:
        print("No performance-related routes found")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()