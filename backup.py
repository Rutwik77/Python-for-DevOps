import shutil
import datetime
import os

def backup_file(source_path, backup_path):
    today = datetime.date.today()
    backup_file_name = os.path.join(backup_path, f"backup_{today}")
    shutil.make_archive(backup_file_name, 'gztar', source_path)

source_path = "H:\python-workshop"
destination_path = "H:\python-workshop\python-backup"

backup_file(source_path, destination_path)
    
