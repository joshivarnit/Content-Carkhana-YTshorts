from apscheduler.schedulers.blocking import BlockingScheduler
from agents.gemini_agent import GeminiAgent
import time
import os

class ContentOrchestrator:
    def __init__(self, config):
        self.config = config
        self.scheduler = BlockingScheduler()
        
        # Initialize Gemini API
        api_key = os.environ.get("GEMINI_API_KEY") or config.get("gemini", {}).get("api_key")
        self.ai_agent = GeminiAgent(api_key=api_key)

    def start(self):
        """Starts the scheduler for the automation loops."""
        print("Initializing Content Carkhana - YT Shorts scheduler...")
        
        # Daily shorts generation loop
        self.scheduler.add_job(
            self.run_pipeline, 
            'cron', 
            hour='12,17,21', # Runs 3 times a day at noon, 5pm, 9pm
            id='daily_shorts'
        )
        
        print("Scheduler started. Press Ctrl+C to exit.")
        try:
            self.scheduler.start()
        except (KeyboardInterrupt, SystemExit):
            pass

    def run_pipeline(self):
        """Executes one full cycle: Research -> Script -> QA -> Produce -> Publish"""
        print("Starting video generation pipeline...")
        
        # 1. Research and choose topic
        topic = self._research_topic()
        
        # 2. Write Script
        script = self.ai_agent.generate_script(topic)
        print(f"Generated Script:\n{script}\n")
        
        # 3. Produce (Abstracted out for now)
        print("Producing video (placeholder)...")
        
        # 4. Publish
        print("Publishing video (placeholder)...")

    def _research_topic(self):
        # Placeholder for topic picking logic
        niches = self.config.get("niches", ["AI", "Tech"])
        print(f"Researching topic in niches: {niches}")
        return niches[0]  # Just picking the first one as an example
