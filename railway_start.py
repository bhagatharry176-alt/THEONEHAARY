#!/usr/bin/env python3
"""
Railway startup script for SAINI DRM Bot
Optimized for Railway platform deployment
"""

import logging
import sys
import os
import time

# Configure logging for Railway
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def check_environment():
    """Check required environment variables"""
    required_vars = ['BOT_TOKEN', 'API_ID', 'API_HASH', 'OWNER']
    missing = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        logging.error(f"❌ Missing required environment variables: {', '.join(missing)}")
        logging.error("💡 Set these variables in Railway dashboard")
        sys.exit(1)
    
    logging.info("✅ All required environment variables found")

def start_telegram_bot():
    """Start the Telegram bot for Railway"""
    try:
        logging.info("🚂 Starting SAINI DRM Bot on Railway...")
        
        # Check environment variables
        check_environment()
        
        # Import and start the bot
        import main
        from modules.vars import API_ID, API_HASH, BOT_TOKEN
        
        logging.info("✅ Environment variables verified")
        
        # Clear webhook and use polling for Railway
        try:
            import requests
            webhook_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
            requests.post(webhook_url, json={"drop_pending_updates": True})
            logging.info("✅ Cleared webhook, using polling mode")
        except Exception as e:
            logging.warning(f"⚠️ Webhook clear failed: {e}")
        
        # Set bot commands and notify owner
        main.reset_and_set_commands()
        main.notify_owner()
        
        logging.info("🤖 Bot starting with polling on Railway...")
        # Start the bot - this blocks
        main.bot.run()
        
    except ImportError as e:
        logging.error(f"❌ Import error: {e}")
        sys.exit(1)
    except Exception as e:
        logging.error(f"❌ Railway bot startup failed: {e}")
        import traceback
        logging.error(f"Full traceback: {traceback.format_exc()}")
        sys.exit(1)

def main():
    """Main entry point for Railway deployment"""
    logging.info("🚂 SAINI DRM Bot - Railway Deployment")
    logging.info("🔧 Platform: Railway")
    logging.info("💡 Mode: Worker Process")
    
    start_telegram_bot()

if __name__ == "__main__":
    main()