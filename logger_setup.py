# logger_setup.py
"""
A utility for redirecting all print() output to both the console and a
timestamped log file in the 'outcomes/' directory.
"""
import sys
import os
import datetime

class TeeLogger:
    """A file-like object that writes to both a file and stdout."""
    def __init__(self, filepath, original_stdout):
        self.file = open(filepath, 'w', encoding='utf-8')
        self.stdout = original_stdout

    def write(self, message):
        self.stdout.write(message)
        self.file.write(message)

    def flush(self):
        # This is important for ensuring output is written in real-time
        self.stdout.flush()
        self.file.flush()
    
    def close(self):
        self.file.close()

def setup_logging(study_name: str):
    """
    Sets up the logging by redirecting sys.stdout.
    
    Args:
        study_name (str): The name of the case study, used for the filename.
        
    Returns:
        A tuple of (original_stdout, logger_instance) for later restoration.
    """
    # 1. Ensure the 'outcomes' directory exists
    outcomes_dir = "outcomes"
    os.makedirs(outcomes_dir, exist_ok=True)

    # 2. Create a unique, timestamped filename
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    # Clean up the study name to be a valid filename
    safe_study_name = "".join(c for c in study_name if c.isalnum() or c in (' ', '_')).rstrip()
    log_filename = f"{safe_study_name}_{timestamp}.md"
    log_filepath = os.path.join(outcomes_dir, log_filename)

    print(f"--- [Logging Enabled] ---")
    print(f"All output for this run will be saved to: {log_filepath}")
    print(f"-------------------------\n")

    # 3. Store the original stdout and create the TeeLogger
    original_stdout = sys.stdout
    logger = TeeLogger(log_filepath, original_stdout)

    # 4. Redirect stdout
    sys.stdout = logger
    
    return original_stdout, logger

def restore_logging(original_stdout, logger):
    """Restores the original stdout and closes the log file."""
    if logger:
        # Redirect back to the original stdout
        sys.stdout = original_stdout
        # Close the file handle
        logger.close()
        print(f"\n--- [Logging Complete] ---")
        print(f"Output saved to the .md file in the 'outcomes' folder.")
        print(f"--------------------------")