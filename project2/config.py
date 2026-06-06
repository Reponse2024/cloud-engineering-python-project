import json
import os


def load_servers():
    env_servers = os.getenv("SERVERS")
    if env_servers:
        urls = [url.strip().strip('"').strip("'") for url in env_servers.split(",")]
        print(f"Loaded {len(urls)} servers from environment variable.")
        return urls

    config_filename = "config.json"
    if os.path.exists(config_filename):
        try:
            with open(config_filename, "r") as file:
                data = json.load(file)
                urls = data.get("servers", [])
                print(f"Loaded {len(urls)} servers from config file.")
                return urls
        except json.JSONDecodeError:
            print("Error: config.json contains invalid JSON syntax.")

    raise FileNotFoundError("Configuration missing. Please set the SERVERS environment variable or create a config.json file.")