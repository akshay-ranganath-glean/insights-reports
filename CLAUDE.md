# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a tutorial project demonstrating Glean API integration in both Python and Node.js. It includes interactive examples, a Streamlit dashboard for analytics visualization, and a Node.js streaming agent example.

## Project Structure

```
chat-tutorial/
├── main.py                    # Core: Streamlit dashboard for Glean analytics
├── examples/                  # Sample code demonstrating API usage
│   └── 001_hello_chat.py     # Basic Glean chat API example
├── notebooks/                 # Jupyter notebooks for debugging/learning
│   ├── 001_chat.ipynb
│   └── 002_get_insights.ipynb
└── troubleshooting/           # Debug tools and experiments
    └── (Node.js SSE streaming example)
```

## Environment Setup

Required environment variables in `.env`:
- `GLEAN_API_TOKEN`: Your Glean API token
- `GLEAN_SERVER_URL`: Your Glean instance URL (e.g., `https://your-instance.glean.com`)

The troubleshooting subdirectory has its own `.env` with additional variables:
- `API_BASE_URL`, `API_TOKEN`, `AGENT_ID`

## Development Commands

### Python (uses uv for dependency management)

```bash
# Install dependencies
uv sync

# Run the Streamlit dashboard
streamlit run main.py

# Run a simple chat example
python examples/001_hello_chat.py

# Work with Jupyter notebooks
jupyter notebook
```

### Node.js (troubleshooting directory)

```bash
cd troubleshooting
npm install  # or yarn install
node index.js "Your query here"
```

## Architecture

### Core Application (main.py)

Streamlit dashboard that fetches and visualizes Glean usage metrics:
- `get_insights()`: Fetches time-series data from Glean Insights API
- `METRIC_LABELS`: Maps metric keys to display names for charts (MAU, WAU, DAU, searches, agent runs)
- Plotly for interactive visualizations
- Date range defaults to last 7 days

### Examples

- **examples/001_hello_chat.py**: Basic Glean chat API example showing request/response pattern

### Learning Materials (notebooks/)

- **001_chat.ipynb**: Interactive exploration of Glean chat API
- **002_get_insights.ipynb**: Insights API experimentation

### Troubleshooting Tools

Server-Sent Events (SSE) streaming example for Glean Agents API:
- Uses `eventsource-parser` to handle SSE stream
- Demonstrates real-time streaming of agent responses
- Supports debug mode for viewing raw SSE chunks

## Key Dependencies

- **Python**: glean-api-client (>=0.12.24), streamlit, plotly, jupyter
- **Node.js**: dotenv, eventsource-parser

## API References

- Glean Client API: https://developers.glean.com/api/client-api/
- Agents streaming endpoint: https://developers.glean.com/api/client-api/agents/create-and-stream-run
