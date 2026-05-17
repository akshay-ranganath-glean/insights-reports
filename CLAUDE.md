# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a tutorial project demonstrating Glean API integration in Python. It includes interactive examples, a Streamlit dashboard for analytics visualization, and Jupyter notebooks for experimentation.

## Project Structure

```
chat-tutorial/
├── main.py                    # Core: Streamlit dashboard for Glean analytics
├── examples/                  # Sample code demonstrating API usage
│   └── 001_hello_chat.py     # Basic Glean chat API example
└── notebooks/                 # Jupyter notebooks for debugging/learning
    ├── 001_chat.ipynb
    └── 002_get_insights.ipynb
```

## Environment Setup

Required environment variables in `.env`:
- `GLEAN_API_TOKEN`: Your Glean API token
- `GLEAN_SERVER_URL`: Your Glean instance URL (e.g., `https://your-instance.glean.com`)

## Development Commands

```bash
# Install dependencies
uv sync

# Run the Streamlit dashboard
uv run streamlit run main.py

# Run a simple chat example
uv run python examples/001_hello_chat.py

# Work with Jupyter notebooks
uv run jupyter notebook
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

## Key Dependencies

- **Python**: glean-api-client (>=0.12.24), streamlit, plotly, jupyter
- **uv**: I like to use `uv` and not reply on `python pip`. So ensure all commands are initialized with `uv` like `uv run streamlit`.

## API References

- Glean Client API: https://developers.glean.com/api/client-api/
