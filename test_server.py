"""
Test script to generate outputs.txt for Assignment 1.5
This script calls all 4 MCP tools and formats the output
"""

import json
from server import (
    get_sample_tool,
    count_by_emotion_tool,
    search_text_tool,
    analyze_emotion_distribution_tool,
    load_emotion_dataset
)

def main():
    # Load dataset first
    print("Loading dataset...")
    load_emotion_dataset()
    print()
    
    # Test 1: get_sample(n=3)
    print("=== get_sample(n=3) ===")
    result1 = get_sample_tool(n=3)
    print(json.dumps(result1, indent=2))
    print()
    
    # Test 2: count_by_emotion(emotion="joy")
    print('=== count_by_emotion(emotion="joy") ===')
    result2 = count_by_emotion_tool(emotion="joy")
    print(json.dumps(result2, indent=2))
    print()
    
    # Test 3: search_text(query="happy")
    print('=== search_text(query="happy") ===')
    result3 = search_text_tool(query="happy", limit=5)
    print(json.dumps(result3, indent=2))
    print()
    
    # Test 4: analyze_emotion_distribution()
    print("=== analyze_emotion_distribution() ===")
    result4 = analyze_emotion_distribution_tool()
    print(json.dumps(result4, indent=2))
    print()

if __name__ == "__main__":
    main()
