# OPS Support Bot

A comprehensive Telegram bot for managing payment transactions and support tickets with webhook integration and automated state machine processing.

## Features

- **Telegram Bot Interface** - Interactive bot for transaction management and support
- **Webhook Integration** - FastAPI webhooks for Tranzify and PayAdmit payment providers
- **Ticket Engine** - Automated ticket processing with state machine
- **Database Integration** - PostgreSQL for persistent data storage
- **Multi-component Architecture** - Bot, webhook server, and ticket engine running concurrently

## Architecture

The application consists of three main components:

1. **Telegram Bot** (`bot/`) - Handles user interactions via Telegram
2. **Webhook Server** (`webhook/`) - Receives payment provider callbacks on port 3000
3. **Ticket Engine** (`ticket_engine/`) - Processes tickets with automated and manual state machines

## Prerequisites

- Python 3.8+
- PostgreSQL database
- Telegram Bot Token
- Node.js (for frontend dependencies)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/OPS4Software/OPS_SupportBot.git
cd OPS_SupportBot
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install Node.js dependencies (optional, for frontend):
```bash
npm install
```

4. Create a `.env` file in the root directory:
```env
TG_TOKEN=your_telegram_bot_token
DATABASE_URL=your_postgresql_connection_string
```

## Configuration

Set up the following environment variables in your `.env` file:

- `TG_TOKEN` - Your Telegram Bot API token
- Database connection parameters (host, port, user, password, database name)

## Running the Application

### Run All Components Together

To start the bot, webhook server, and ticket engine simultaneously:

```bash
python main.py
```

### Run Components Separately

Start only the Telegram bot:
```bash
python start_bot.py
```

Start only the webhook server:
```bash
python start_webhook.py
```

Start only the ticket engine:
```bash
python start_ticket_engine.py
```

## Project Structure

```
OPS_SupportBot/
├── app/                          # Application utilities
│   ├── external_connections/     # External service connections
│   └── utils/                    # Helper utilities
├── bot/                          # Telegram bot
│   ├── handlers/                 # Message and command handlers
│   ├── request_state_machines/   # State machine logic
│   └── bot.py                    # Bot initialization
├── handlers/                     # Additional handlers
├── ticket_engine/                # Ticket processing engine
│   ├── auto_request_state.py    # Automated ticket processing
│   ├── manual_request_state.py  # Manual ticket processing
│   └── ticket_engine.py         # Main ticket engine
├── webhook/                      # Webhook server
│   └── webhook.py               # FastAPI webhook endpoints
├── utils/                        # Utility functions
├── main.py                       # Main entry point
├── requirements.txt              # Python dependencies
└── .env                          # Environment variables (create this)
```

## API Endpoints

### Webhooks

- `POST /webhook/tranzify` - Receives callbacks from Tranzify payment provider
- `POST /webhook/pa` - Receives callbacks from PayAdmit payment provider

Both endpoints forward received data to configured Telegram chats.

## Development

### Testing

Run tests using pytest:
```bash
pytest
```

or using npm:
```bash
npm test
```

## Dependencies

### Python Packages
- `aiogram` - Telegram Bot framework
- `fastapi` - Web framework for webhooks
- `uvicorn` - ASGI server
- `psycopg2-binary` - PostgreSQL adapter
- `aiohttp` - Async HTTP client
- `python-dotenv` - Environment variable management

### Node.js Packages (Frontend)
- `react` - UI framework
- `vite` - Build tool
- `@vkruglikov/react-telegram-web-app` - Telegram WebApp integration

## License

See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please use the GitHub issue tracker.
