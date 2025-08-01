#!/usr/bin/env python3
"""
OpenWebUI CLI Tool

A simple CLI tool to interact with OpenWebUI instance using the "General Agent" model.
"""

import os
import sys
import json
from typing import Optional
import typer
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = typer.Typer(help="OpenWebUI CLI Tool - Send messages to General Agent model")

class OpenWebUIClient:
    """Client for interacting with OpenWebUI API"""

    def __init__(self, base_url: str, api_key: str, model: str = "General Agent"):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.model = model
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }

    def send_message(self, message: str) -> dict:
        """Send a message to the OpenWebUI chat completions endpoint"""
        url = f"{self.base_url}/api/chat/completions"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        }

        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            typer.echo(f"Error: Failed to send message to OpenWebUI: {e}", err=True)
            raise typer.Exit(1)

    def get_models(self) -> dict:
        """Get available models from OpenWebUI"""
        url = f"{self.base_url}/api/models"

        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            typer.echo(f"Error: Failed to get models from OpenWebUI: {e}", err=True)
            raise typer.Exit(1)

def get_config() -> tuple[str, str, str]:
    """Get configuration from environment variables"""
    api_key = os.getenv('OPENWEBUI_API_KEY')
    base_url = os.getenv('OPENWEBUI_BASE_URL')
    model = os.getenv('OPENWEBUI_MODEL', 'General Agent')

    if not api_key:
        typer.echo("Error: OPENWEBUI_API_KEY environment variable is required", err=True)
        typer.echo("Please set it in your .env file or as an environment variable", err=True)
        raise typer.Exit(1)

    if not base_url:
        typer.echo("Error: OPENWEBUI_BASE_URL environment variable is required", err=True)
        typer.echo("Please set it in your .env file or as an environment variable", err=True)
        raise typer.Exit(1)

    return base_url, api_key, model

@app.command()
def chat(
    message: str = typer.Argument(..., help="Message to send to the General Agent"),
    model: Optional[str] = typer.Option(None, "--model", "-m", help="Override the default model"),
    json_output: bool = typer.Option(False, "--json", help="Output raw JSON response"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output")
):
    """Send a message to the OpenWebUI General Agent model"""

    # Get configuration
    base_url, api_key, default_model = get_config()
    selected_model = model or default_model

    if verbose:
        typer.echo(f"Using model: {selected_model}")
        typer.echo(f"Base URL: {base_url}")

    # Create client and send message
    client = OpenWebUIClient(base_url, api_key, selected_model)

    if verbose:
        typer.echo(f"Sending message: {message}")

    try:
        response = client.send_message(message)

        if json_output:
            # Output raw JSON response
            typer.echo(json.dumps(response, indent=2))
        else:
            # Extract and display the response content
            if 'choices' in response and len(response['choices']) > 0:
                content = response['choices'][0].get('message', {}).get('content', '')
                if content:
                    typer.echo(content)
                else:
                    typer.echo("No content in response")
                    if verbose:
                        typer.echo(f"Full response: {json.dumps(response, indent=2)}")
            else:
                typer.echo("Unexpected response format")
                if verbose:
                    typer.echo(f"Full response: {json.dumps(response, indent=2)}")

    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(1)

@app.command()
def models():
    """List available models from OpenWebUI"""

    # Get configuration
    base_url, api_key, _ = get_config()

    # Create client and get models
    client = OpenWebUIClient(base_url, api_key)

    try:
        response = client.get_models()

        if 'data' in response:
            typer.echo("Available models:")
            for model in response['data']:
                model_id = model.get('id', 'Unknown')
                model_name = model.get('name', model_id)
                typer.echo(f"  - {model_id} ({model_name})")
        else:
            typer.echo("No models found or unexpected response format")
            typer.echo(f"Response: {json.dumps(response, indent=2)}")

    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(1)

@app.command()
def config():
    """Show current configuration"""

    api_key = os.getenv('OPENWEBUI_API_KEY')
    base_url = os.getenv('OPENWEBUI_BASE_URL')
    model = os.getenv('OPENWEBUI_MODEL', 'General Agent')

    typer.echo("Current configuration:")
    typer.echo(f"  Base URL: {base_url or 'Not set'}")
    typer.echo(f"  API Key: {'Set' if api_key else 'Not set'}")
    typer.echo(f"  Model: {model}")

    if not api_key or not base_url:
        typer.echo("\nMissing configuration! Please set the required environment variables.")
        typer.echo("Copy .env.example to .env and fill in your values.")

if __name__ == "__main__":
    app()
