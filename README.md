# OpenWebUI CLI Tool

A Python CLI tool to interact with OpenWebUI instance, specifically the "General Agent" model.

## Features

- 🚀 Send messages to OpenWebUI "General Agent" model
- 📝 Print responses from the model  
- 🎯 Simple command-line interface using typer
- 🔧 Configurable via environment variables
- 📊 Support for JSON output and verbose mode
- 🔍 List available models
- ⚙️ Configuration validation

## Quick Start

1. **Clone and setup:**
   ```bash
   git clone <repository-url>
   cd openwebui_cli_tool
   pip install -r requirements.txt
   ```

2. **Configure:**
   ```bash
   cp .env.example .env
   # Edit .env with your OpenWebUI details
   ```

3. **Use:**
   ```bash
   python openwebui_cli.py chat "Hello, how are you?"
   ```

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Set your API key and OpenWebUI base URL as environment variables:

```bash
export OPENWEBUI_API_KEY="your_api_key_here"
export OPENWEBUI_BASE_URL="https://dev.42.advance.io"
export OPENWEBUI_MODEL="General Agent"  # Optional
```

Or create a `.env` file:
```bash
cp .env.example .env
# Edit .env with your values
```

## Usage

### Basic Commands

```bash
# Send a message
python openwebui_cli.py chat "Your message here"

# List available models
python openwebui_cli.py models

# Check configuration
python openwebui_cli.py config

# Get help
python openwebui_cli.py --help
```

### Advanced Options

```bash
# Verbose output
python openwebui_cli.py chat "Hello" --verbose

# JSON output
python openwebui_cli.py chat "Hello" --json

# Use different model
python openwebui_cli.py chat "Hello" --model "Different Model"
```

## API Key Setup

1. Go to your OpenWebUI instance (e.g., https://dev.42.advance.io)
2. Navigate to Settings > Account
3. Generate or copy your API key
4. Add it to your `.env` file or environment variables

## Requirements

- Python 3.7+
- typer
- requests
- python-dotenv

## Project Structure

```
openwebui_cli_tool/
├── openwebui_cli.py    # Main CLI application
├── requirements.txt    # Python dependencies
├── .env.example       # Environment template
├── .gitignore         # Git ignore rules
├── README.md          # This file
└── USAGE.md           # Detailed usage examples
```

## Development

This project uses:
- **typer** for CLI interface
- **requests** for HTTP API calls
- **python-dotenv** for environment variable management

## License

MIT License
