const { createParser } = require('eventsource-parser');
const dotenv = require('dotenv');
dotenv.config();

// ============ CONFIGURATION ============
// Uses the new Agents API: https://developers.glean.com/api/client-api/agents/create-and-stream-run
const CONFIG = {
    API_BASE_URL: process.env.API_BASE_URL, // Your Glean backend url
    API_TOKEN: process.env.API_TOKEN, // Your client API token
    AGENT_ID: process.env.AGENT_ID,  // The agent ID to run
    DEBUG: false, // Use to print raw chunks and debug complete outputs.
};

// ============ MESSAGE PROCESSOR ============

function extractText(message) {
    if (message.role !== 'GLEAN_AI') {
        return null;
    }

    if (!message.content || message.content.length === 0) {
        return null;
    }

    const textParts = [];
    for (const item of message.content) {
        if (item.text) {
            textParts.push(item.text);
        }
    }

    return textParts.length > 0 ? textParts.join('') : null;
}

function parseEventData(data) {
    const parsed = JSON.parse(data);
    if (!parsed.messages || !Array.isArray(parsed.messages)) {
        return [];
    }
    return parsed.messages.map(extractText).filter(Boolean);
}

// ============ OUTPUT PROCESSORS ============

class OutputProcessor {
    constructor() {
        this.fullText = '';
    }

    onEvent(event) {
        if (!event.data) return;

        try {
            const texts = parseEventData(event.data);
            for (const text of texts) {
                process.stdout.write(text);
                this.fullText += text;
            }
        } catch (e) {
            console.error('Failed to parse event:', e.message);
        }
    }

    onChunk(chunk) {}

    onComplete() {
        console.log('\n\n--- COMPLETE ---');
        console.log('Total characters:', this.fullText.length);
    }

    getFullText() {
        return this.fullText;
    }
}

class DebugOutputProcessor {
    constructor() {
        this.fullText = '';
        this.eventCount = 0;
        this.chunkCount = 0;
    }

    onEvent(event) {
        this.eventCount++;
        console.log(`\n[EVENT ${this.eventCount}] type=${event.event || 'message'}`);
        console.log('Data preview:', event.data?.substring(0, 200));

        if (event.data) {
            try {
                const parsed = JSON.parse(event.data);
                console.log('Keys:', Object.keys(parsed));
                if (parsed.messages?.[0]) {
                    console.log('Message keys:', Object.keys(parsed.messages[0]));
                }
            } catch (e) {}

            try {
                const texts = parseEventData(event.data);
                for (const text of texts) {
                    process.stdout.write(text);
                    this.fullText += text;
                }
            } catch (e) {
                console.error('Failed to parse event:', e.message);
            }
        }
    }

    onChunk(chunk) {
        this.chunkCount++;
        if (this.chunkCount <= 3) {
            console.log(`\n[CHUNK ${this.chunkCount}] length=${chunk.length}`);
            console.log('Raw:', chunk.substring(0, 300));
        }
    }

    onComplete() {
        console.log(`\nTotal chunks: ${this.chunkCount}, Total events: ${this.eventCount}`);
        console.log('\n\n--- COMPLETE ---');
        console.log('Total characters:', this.fullText.length);
    }

    getFullText() {
        return this.fullText;
    }
}

// ============ STREAMING AGENT RUN ============

async function runAgentStreaming(userQuery) {
    const url = `${CONFIG.API_BASE_URL}/rest/api/v1/agents/runs/stream`;

    const payload = {
        agent_id: CONFIG.AGENT_ID,
        messages: [
            {
                content: [{ text: userQuery, type: 'text' }],
                role: 'USER',
            }
        ],
        stream: true
    };

    console.log('Query:', userQuery);
    console.log('URL:', url);
    console.log('Agent ID:', CONFIG.AGENT_ID);
    console.log('---\n');

    const response = await fetch(url, {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${CONFIG.API_TOKEN}`,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
    });

    if (!response.ok) {
        const errorBody = await response.text();
        throw new Error(`HTTP ${response.status}: ${errorBody}`);
    }

    const processor = CONFIG.DEBUG ? new DebugOutputProcessor() : new OutputProcessor();

    const parser = createParser({
        onEvent: (event) => processor.onEvent(event)
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();

    while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        const chunk = decoder.decode(value, { stream: true });
        processor.onChunk(chunk);
        parser.feed(chunk);
    }

    processor.onComplete();
    return processor.getFullText();
}

// ============ MAIN ============

async function main() {
    const testQuery = process.argv[2] || 'I need help filing a request';

    try {
        await runAgentStreaming(testQuery);
    } catch (error) {
        console.error('Error:', error.message);
        process.exit(1);
    }
}

main();
