# System42 CLI Tool - Usage Examples

## Basic Setup

1. Copy the environment template:
```bash
cp .env.example .env
```

2. Edit `.env` file with your System42 instance details:
```bash
OPENWEBUI_API_KEY=your_actual_api_key_here
OPENWEBUI_BASE_URL=https://dev.42.advance.io
OPENWEBUI_MODEL=General Agent
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage Examples

### Basic Chat
```bash
python system42_cli.py chat "Hello, how are you?"
```

### Chat with Verbose Output
```bash
python system42_cli.py chat "What is Python?" --verbose
```

### Chat with JSON Output
```bash
python system42_cli.py chat "Explain AI" --json
```

### Use Different Model
```bash
python system42_cli.py chat "Hello" --model "Different Model Name"
```

### List Available Models
```bash
python system42_cli.py models
```

### Check Configuration
```bash
python system42_cli.py config
```

## Environment Variables

- `OPENWEBUI_API_KEY`: Your System42 API key (required)
- `OPENWEBUI_BASE_URL`: Your System42 instance URL (required)
- `OPENWEBUI_MODEL`: Default model name (optional, defaults to "General Agent")

## API Key Generation

To get your API key:
1. Go to your System42 instance (https://dev.42.advance.io)
2. Navigate to Settings > Account
3. Generate or copy your API key
4. Add it to your `.env` file
