"""
MCP Server for Emotion Dataset Processing
Assignment 1.5: MCP on HiPerGator

This server provides 4 tools for analyzing the dair-ai/emotion dataset:
1. get_sample(n) - Get n random samples
2. count_by_emotion(emotion) - Count samples by emotion
3. search_text(query, limit) - Search text in samples
4. analyze_emotion_distribution() - Get emotion statistics
"""

import asyncio
import json
import random
from typing import Any
from collections import Counter
import os
from dotenv import load_dotenv

from mcp.server import Server
from mcp.types import Tool, TextContent
from mcp.server.stdio import stdio_server

# Load environment variables
load_dotenv()

# Import datasets library
try:
    from datasets import load_dataset
except ImportError:
    print("Error: datasets library not installed. Run: pip install datasets")
    exit(1)

# Global variable to store dataset
emotion_dataset = None

# Emotion label mapping
EMOTION_LABELS = {
    0: "sadness",
    1: "joy",
    2: "love",
    3: "anger",
    4: "fear",
    5: "surprise"
}

def load_emotion_dataset():
    """Load the emotion dataset from Hugging Face"""
    global emotion_dataset
    
    if emotion_dataset is not None:
        return
    
    try:
        # Get Hugging Face token from environment
        token = os.getenv("HUGGINGFACE_TOKEN")
        
        # Load dataset
        print("Loading emotion dataset from Hugging Face...")
        dataset = load_dataset("dair-ai/emotion", trust_remote_code=True, token=token)
        
        # Use the training split
        emotion_dataset = dataset["train"]
        print(f"Dataset loaded successfully! Total samples: {len(emotion_dataset)}")
        
    except Exception as e:
        print(f"Error loading dataset: {e}")
        raise

def get_sample_tool(n: int = 5) -> dict:
    """
    Get n random samples from the dataset
    
    Args:
        n: Number of samples to retrieve (default: 5)
    
    Returns:
        Dictionary with sample data
    """
    if emotion_dataset is None:
        load_emotion_dataset()
    
    # Validate n
    n = max(1, min(n, 100))  # Limit between 1 and 100
    
    # Get random indices
    total_samples = len(emotion_dataset)
    indices = random.sample(range(total_samples), n)
    
    # Get samples
    samples = []
    for idx in indices:
        sample = emotion_dataset[idx]
        samples.append({
            "text": sample["text"],
            "emotion": EMOTION_LABELS[sample["label"]],
            "label": sample["label"]
        })
    
    return {
        "count": n,
        "samples": samples
    }

def count_by_emotion_tool(emotion: str) -> dict:
    """
    Count samples for a specific emotion
    
    Args:
        emotion: Emotion name (sadness, joy, love, anger, fear, surprise)
    
    Returns:
        Dictionary with count information
    """
    if emotion_dataset is None:
        load_emotion_dataset()
    
    # Normalize emotion input
    emotion = emotion.lower().strip()
    
    # Find the emotion label
    emotion_label = None
    for label, name in EMOTION_LABELS.items():
        if name == emotion:
            emotion_label = label
            break
    
    if emotion_label is None:
        return {
            "error": f"Invalid emotion. Valid options: {', '.join(EMOTION_LABELS.values())}",
            "count": 0
        }
    
    # Count samples with this emotion
    count = sum(1 for sample in emotion_dataset if sample["label"] == emotion_label)
    
    # Calculate percentage
    percentage = (count / len(emotion_dataset)) * 100
    
    return {
        "emotion": emotion,
        "count": count,
        "total_samples": len(emotion_dataset),
        "percentage": round(percentage, 2)
    }

def search_text_tool(query: str, limit: int = 10) -> dict:
    """
    Search for text in samples
    
    Args:
        query: Search query string
        limit: Maximum number of results (default: 10)
    
    Returns:
        Dictionary with search results
    """
    if emotion_dataset is None:
        load_emotion_dataset()
    
    # Normalize query
    query = query.lower().strip()
    
    if not query:
        return {
            "error": "Query cannot be empty",
            "results": []
        }
    
    # Search through dataset
    results = []
    for idx, sample in enumerate(emotion_dataset):
        if query in sample["text"].lower():
            results.append({
                "text": sample["text"],
                "emotion": EMOTION_LABELS[sample["label"]],
                "label": sample["label"]
            })
            
            if len(results) >= limit:
                break
    
    return {
        "query": query,
        "count": len(results),
        "limit": limit,
        "results": results
    }

def analyze_emotion_distribution_tool() -> dict:
    """
    Analyze the distribution of emotions in the dataset
    
    Returns:
        Dictionary with emotion statistics
    """
    if emotion_dataset is None:
        load_emotion_dataset()
    
    # Count emotions
    emotion_counts = Counter(sample["label"] for sample in emotion_dataset)
    
    total_samples = len(emotion_dataset)
    
    # Build distribution
    distribution = []
    for label in sorted(EMOTION_LABELS.keys()):
        count = emotion_counts.get(label, 0)
        percentage = (count / total_samples) * 100
        
        distribution.append({
            "emotion": EMOTION_LABELS[label],
            "label": label,
            "count": count,
            "percentage": round(percentage, 2)
        })
    
    return {
        "total_samples": total_samples,
        "distribution": distribution,
        "most_common": EMOTION_LABELS[emotion_counts.most_common(1)[0][0]],
        "least_common": EMOTION_LABELS[emotion_counts.most_common()[-1][0]]
    }

# Create MCP server
app = Server("emotion-dataset-server")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools"""
    return [
        Tool(
            name="get_sample",
            description="Get n random samples from the emotion dataset",
            inputSchema={
                "type": "object",
                "properties": {
                    "n": {
                        "type": "number",
                        "description": "Number of samples to retrieve (1-100)",
                        "default": 5
                    }
                }
            }
        ),
        Tool(
            name="count_by_emotion",
            description="Count samples for a specific emotion (sadness, joy, love, anger, fear, surprise)",
            inputSchema={
                "type": "object",
                "properties": {
                    "emotion": {
                        "type": "string",
                        "description": "Emotion name (sadness, joy, love, anger, fear, surprise)"
                    }
                },
                "required": ["emotion"]
            }
        ),
        Tool(
            name="search_text",
            description="Search for text in samples",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query string"
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results",
                        "default": 10
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="analyze_emotion_distribution",
            description="Analyze the distribution of emotions across the entire dataset",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls"""
    
    try:
        if name == "get_sample":
            n = arguments.get("n", 5)
            result = get_sample_tool(n)
            
        elif name == "count_by_emotion":
            emotion = arguments.get("emotion")
            result = count_by_emotion_tool(emotion)
            
        elif name == "search_text":
            query = arguments.get("query")
            limit = arguments.get("limit", 10)
            result = search_text_tool(query, limit)
            
        elif name == "analyze_emotion_distribution":
            result = analyze_emotion_distribution_tool()
            
        else:
            result = {"error": f"Unknown tool: {name}"}
        
        return [TextContent(
            type="text",
            text=json.dumps(result, indent=2)
        )]
        
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({"error": str(e)}, indent=2)
        )]

async def main():
    """Main entry point"""
    # Load dataset on startup
    load_emotion_dataset()
    
    # Run server
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())
