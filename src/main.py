import yaml
import os
import argparse
from core.orchestrator import ContentOrchestrator

def load_config(config_path="config/settings.yaml"):
    if not os.path.exists(config_path):
        print(f"Config file {config_path} not found. Please copy settings.example.yaml to settings.yaml")
        return {}
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def main():
    parser = argparse.ArgumentParser(description="Content Carkhana - YouTube Shorts")
    parser.add_argument("--run-now", action="store_true", help="Run the generation pipeline immediately instead of waiting for scheduler")
    args = parser.parse_args()

    config = load_config()
    orchestrator = ContentOrchestrator(config)

    if args.run_now:
        print("Running pipeline immediately...")
        orchestrator.run_pipeline()
    else:
        print("Starting orchestrator scheduler...")
        orchestrator.start()

if __name__ == "__main__":
    main()
