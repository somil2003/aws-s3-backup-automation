import shutil
import os
import datetime

def backup_file(source,destination):
  today=datetime.date.today()
  backup_file_name=os.path.join(destination,f"backup_{today}")
  print(backup_file_name)
  shutil.make_archive(backup_file_name,'gztar',source)

source = "C:/Users/ASUS/OneDrive/Desktop/aws-py-project"
destination= "C:/Users/ASUS/OneDrive/Desktop/aws-py-project/backup"
backup_file(source,destination)