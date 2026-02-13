# CIS6930 Assignment 1.5: MCP on HiPerGator

This repository contains an MCP (Model Context Protocol) server that processes the dair-ai/emotion dataset from Hugging Face.

## Features

The MCP server provides 4 tools:

1. **get_sample(n)** - Get n random samples from the dataset
2. **count_by_emotion(emotion)** - Count samples for a specific emotion
3. **search_text(query, limit)** - Search for text in samples
4. **analyze_emotion_distribution()** - Get emotion statistics

## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/cis6930sp26-assignment1.5.git
cd cis6930sp26-assignment1.5
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install mcp datasets python-dotenv
```

Or install from pyproject.toml:

```bash
pip install -e .
```

### 4. Configure Environment

Create a `.env` file with your Hugging Face token:

```bash
cp .env.example .env
# Edit .env and add your actual Hugging Face token
```

Get your token from: https://huggingface.co/settings/tokens

### 5. Run the Server

```bash
python server.py
```

### 6. Generate Test Outputs

```bash
python test_server.py > outputs.txt
```

Then edit `outputs.txt` to add your GatorLink and node information at the top:

```
GatorLink: YOUR_GATORLINK
Node: YOUR_NODE_NAME

=== get_sample(n=3) ===
...
```

## HiPerGator Specific Instructions

### Request Interactive Node

```bash
srun --account=YOUR_ACCOUNT --qos=YOUR_QOS --ntasks=1 --cpus-per-task=2 --mem=4gb --time=02:00:00 --pty bash -i
```

### Load Python Module

```bash
module load python/3.11
```

### Setup and Run

```bash
cd ~/cis6930sp26-assignment1.5
python -m venv venv
source venv/bin/activate
pip install mcp datasets python-dotenv
python test_server.py > outputs.txt
```

## Project Structure

```
cis6930sp26-assignment1.5/
├── server.py              # MCP server implementation
├── test_server.py         # Test script for generating outputs
├── pyproject.toml         # Project dependencies
├── .env.example           # Example environment file
├── outputs.txt            # Tool call outputs (generated)
└── README.md              # This file
```

## Emotion Labels

The dataset uses the following emotion labels:

- 0: sadness
- 1: joy
- 2: love
- 3: anger
- 4: fear
- 5: surprise

## Dependencies

- Python 3.10+
- mcp >= 1.0.0
- datasets >= 2.14.0
- python-dotenv >= 1.0.0

## License

This is a course assignment for CIS6930 at the University of Florida.

## Author

YOUR_NAME (YOUR_GATORLINK@ufl.edu)
