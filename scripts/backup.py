import os 
import shutil
import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s') 

SOURCE_DIR = os.getenv("BACKUP_SOURCE", "/data/source")
DEST_DIR = os.getenv("BACKUP_DEST", "/data/backups")
MAX_BACKUPS = int(os.getenv("MAX_BACKUPS", "7"))

def run_backup():
    os.makedirs(SOURCE_DIR, exist_ok=True)
    os.makedirs(DEST_DIR,   exist_ok=True)

    ts = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    dest = os.path.join(DEST_DIR, f"backup_{ts}")
    logging.info(f"backup : {SOURCE_DIR} vers {dest}")
    shutil.copytree(SOURCE_DIR, dest)
    logging.info("backup terimné avec succcés")
    clean_old_backups()

def clean_old_backups():
    backups = sorted(os.listdir(DEST_DIR))
    while len(backups) > MAX_BACKUPS:
        old = os.path.join(DEST_DIR, backups.pop[0])
        shutil.rmtree(old)
        logging.info(f"Ancien backup supprimé: {old}")

if __name__ == "__main__":
    run_backup()