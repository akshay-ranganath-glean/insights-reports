# Glean API Tutorial

A comprehensive tutorial project demonstrating how to integrate with the Glean API using both Python and Node.js. This project includes a Streamlit analytics dashboard, example scripts, interactive Jupyter notebooks, and debugging tools.

## Features

### 🎯 Streamlit Analytics Dashboard (`main.py`)
- **Usage Metrics**: Monitor Monthly, Weekly, and Daily Active Users (MAU/WAU/DAU) across all Glean products
- **Product Breakdown**: View active users for Search, Assistant, and Agents separately
- **Interactive Charts**: Visualize time-series data with Plotly
- **Customizable Date Ranges**: Select any date range to analyze historical data
- **Search Satisfaction**: Track search session satisfaction metrics

### 📚 Learning Resources
- **Example Scripts**: Simple, focused examples of Glean API usage
- **Jupyter Notebooks**: Interactive exploration and debugging of Glean APIs
- **Troubleshooting Tools**: Node.js SSE streaming example for debugging agent responses

## Prerequisites

- **Python**: 3.13 or higher
- **Node.js**: 18.0.0 or higher (for troubleshooting tools)
- **Glean Account**: API token and server URL

## Installation

### 1. Clone the repository

```bash
cd chat-tutorial
```

### 2. Set up Python environment

```bash
# Install dependencies using uv
uv sync

# Or create a virtual environment manually
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r pyproject.toml
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GLEAN_API_TOKEN=your_api_token_here
GLEAN_SERVER_URL=https://your-instance.glean.com
```

### 4. (Optional) Set up Node.js troubleshooting tools

```bash
cd troubleshooting
npm install  # or yarn install
```

Create a `.env` file in the `troubleshooting/` directory:

```env
API_BASE_URL=https://your-instance.glean.com
API_TOKEN=your_api_token_here
AGENT_ID=your_agent_id_here
```

## Usage

### Run the Streamlit Dashboard

```bash
streamlit run main.py
```

The dashboard will open in your browser at `http://localhost:8501`.

**Using the Dashboard:**
1. Set your desired **Start Date** and **End Date** in the sidebar
2. Select which **metrics/charts** you want to display
3. Click **Update Report** to fetch data
4. View the **Summary** tab for aggregate metrics
5. Switch to the **Charts** tab for time-series visualizations

### Run Example Scripts

```bash
# Basic chat API example
python examples/001_hello_chat.py
```

This will send a query to the Glean chat API and save the response to `resp.txt`.

### Work with Jupyter Notebooks

```bash
# Start Jupyter
jupyter notebook

# Or use Jupyter Lab
jupyter lab
```

Navigate to the `notebooks/` directory and open:
- `001_chat.ipynb` - Chat API exploration
- `002_get_insights.ipynb` - Insights API experimentation

### Use Node.js Troubleshooting Tools

```bash
cd troubleshooting
node index.js "What is our vacation policy?"
```

Set `DEBUG: true` in `index.js` to see raw SSE chunks and detailed event information.

## Project Structure

```
chat-tutorial/
├── main.py                          # Streamlit analytics dashboard (CORE)
├── examples/
│   └── 001_hello_chat.py           # Basic Glean chat API example
├── notebooks/
│   ├── 001_chat.ipynb              # Interactive chat API exploration
│   └── 002_get_insights.ipynb      # Insights API experimentation
├── troubleshooting/
│   ├── index.js                     # Node.js SSE streaming debugger
│   ├── package.json
│   └── README.md
├── .env                             # Environment variables (create this)
├── pyproject.toml                   # Python dependencies
└── README.md                        # This file
```

## Available Metrics

The Streamlit dashboard can visualize the following metrics:

### Active Users
- **Search**: Monthly/Weekly/Daily Active Users for search functionality
- **Agents**: Monthly/Weekly/Daily Active Users for agents
- **Assistant**: Monthly/Weekly/Daily Active Users for assistant
- **Overall**: Combined Monthly/Weekly/Daily Active Users

### Usage Metrics
- **Searches Over Time**: Total number of searches
- **Assistant Interactions**: Total assistant interactions
- **Agent Runs**: Total number of agent executions

### Summary Metrics
- Employee count
- Total signups
- Search session satisfaction rate
- Unique users per product

## Environment Variables

### Required (Python)

| Variable | Description | Example |
|----------|-------------|---------|
| `GLEAN_API_TOKEN` | Your Glean API authentication token | `glean_abc123...` |
| `GLEAN_SERVER_URL` | Your Glean instance URL | `https://company.glean.com` |

### Required (Node.js - Troubleshooting Tools)

| Variable | Description | Example |
|----------|-------------|---------|
| `API_BASE_URL` | Glean backend URL | `https://company.glean.com` |
| `API_TOKEN` | Client API token | `glean_abc123...` |
| `AGENT_ID` | The agent ID to run queries against | `agent_xyz789...` |

## Dependencies

### Python
- **glean-api-client** (>=0.12.24) - Official Glean API client
- **streamlit** (>=1.57.0) - Web dashboard framework
- **plotly** (>=6.7.0) - Interactive charting library
- **jupyter** (>=1.1.1) - Interactive notebooks
- **python-dotenv** (>=0.9.9) - Environment variable management
- **pandas** - Data manipulation

### Node.js
- **dotenv** - Environment variable loading
- **eventsource-parser** - Server-Sent Events parser for streaming

## Troubleshooting

### "No data available for metric"
- Ensure your date range has sufficient data
- Check that your API token has access to insights data
- Verify your Glean instance has the requested metrics enabled

### Connection errors
- Verify `GLEAN_SERVER_URL` is correct (include `https://`)
- Check that your API token is valid and not expired
- Ensure you have network access to your Glean instance

### Import errors
- Run `uv sync` to install all dependencies
- Verify you're using Python 3.13 or higher with `python --version`

## API Documentation

- **Glean Client API**: [https://developers.glean.com/api/client-api/](https://developers.glean.com/api/client-api/)
- **Insights API**: [https://developers.glean.com/api/client-api/insights/](https://developers.glean.com/api/client-api/insights/)
- **Agents Streaming**: [https://developers.glean.com/api/client-api/agents/create-and-stream-run](https://developers.glean.com/api/client-api/agents/create-and-stream-run)

## License

This is a tutorial project for learning purposes.
