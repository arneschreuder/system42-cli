# OpenWebUI CLI Tool

A Python CLI tool to interact with OpenWebUI instance, specifically the "General Agent" model.

## Features

- Send messages to OpenWebUI "General Agent" model
- Print responses from the model
- Simple command-line interface using typer

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python openwebui_cli.py "Your message here"
```

## Configuration

Set your API key and OpenWebUI base URL as environment variables:

```bash
export OPENWEBUI_API_KEY="your_api_key_here"
export OPENWEBUI_BASE_URL="https://your-openwebui-instance.com"
```
