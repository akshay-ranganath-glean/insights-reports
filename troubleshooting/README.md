# Glean Agent Stream Example

Example demonstrating how to stream responses from the Glean Agents API using Server-Sent Events (SSE).

## Prerequisites

- Node.js 18+ (uses native `fetch`)
- A Glean API token
- An Agent ID

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Configure the script by editing `index.js`:
   ```javascript
   const CONFIG = {
       API_BASE_URL: 'https://your-instance.glean.com',
       API_TOKEN: 'your-api-token',
       AGENT_ID: 'your-agent-id',
       DEBUG: false,
   };
   ```

## Usage

Run with a query:
```bash
node index.js "What is our vacation policy?"
```

Or use npm:
```bash
npm start -- "What is our vacation policy?"
```

## Sample Output

```
Query: What is our vacation policy?
URL: https://your-instance.glean.com/rest/api/v1/agents/runs/stream
Agent ID: abc123def456
---

Thank you for reaching out about our vacation policy. Here's what you need to know:

**Paid Time Off (PTO)**
- Full-time employees receive 20 days of PTO per year
- PTO accrues monthly at 1.67 days per month
- Unused PTO carries over up to a maximum of 10 days

**How to Request Time Off**
1. Submit your request through Workday at least 2 weeks in advance
2. Your manager will review and approve the request
3. You'll receive an email confirmation once approved

For more details, see the Employee Handbook or contact HR.

--- COMPLETE ---
Total characters: 512
```

## Debug Mode

Set `DEBUG: true` in the config to see:
- Raw SSE chunks as they arrive
- Parsed event structure
- Event and chunk counts

### Debug Output Sample

```
Query: Hello
URL: https://your-instance.glean.com/rest/api/v1/agents/runs/stream
Agent ID: abc123def456
---

[CHUNK 1] length=105
Raw: id: 1
event: message
data: {"messages":[{"role":"GLEAN_AI","content":[{"text":"Hello","type":"text"}]}]}

[EVENT 1] type=message
Data preview: {"messages":[{"role":"GLEAN_AI","content":[{"text":"Hello","type":"text"}]}]}
Keys: [ 'messages' ]
Message keys: [ 'role', 'content' ]
Hello
Total chunks: 15, Total events: 15

--- COMPLETE ---
Total characters: 45
```

## API Reference

This example uses the Glean Agents API streaming endpoint:
- **Endpoint**: `POST /rest/api/v1/agents/runs/stream`
- **Docs**: https://developers.glean.com/api/client-api/agents/create-and-stream-run

## How It Works

1. Sends a POST request with `stream: true` to the Agents API
2. Uses `eventsource-parser` to parse SSE events from the response stream
3. Extracts text content from `GLEAN_AI` messages
4. Outputs text to stdout as it arrives
