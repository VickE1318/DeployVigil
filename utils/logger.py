import logging
import os

def setup_logger():
    os.makedirs("logs", exist_ok=True) #Create a folder called "logs" if it doesn't exist
    logging.basicConfig( #coinfiguring the basics of  log
        filename="logs/deployvigil.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s")
    return logging.getLogger("Deploygaurd")