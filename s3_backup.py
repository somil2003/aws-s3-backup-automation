#Automated the Backup process to S3 Bucket using Boto3 to save memory and disc space on local system.

#This Python project automates the process of:

#Creating a compressed backup (.tar.gz) of a local folder.

#Uploading the backup to an AWS S3 bucket.

#Reducing local storage usage by offloading backups to the cloud.

#Libraries
import boto3
s3=boto3.resource("s3")
import shutil
import os
import datetime



#creating backup
def backup_file(source,destination):
  today=datetime.date.today()
  backup_file_name=os.path.join(destination,f"backup_{today}")
  print(backup_file_name)
  shutil.make_archive(backup_file_name,'gztar',source)
  return f"{backup_file_name}.tar.gz"





#Display Bucker
def show_bucket(s3):
  print("Available buckets are::")
  for bucket in s3.buckets.all():
    print(bucket.name)

#Create Bucket
def create_bucket(bucket_name):
  s3.create_bucket(Bucket=""+bucket_name)
  print("bucket created successfully")

#Upload Backup to S3
def upload_backup(s3, backup_file_path, bucket_name, key_name):
    with open(backup_file_path, 'rb') as data:
        s3.Bucket(bucket_name).put_object(Key=key_name, Body=data)
    print("✅ File uploaded successfully")
    os.remove(backup_file_path)
    print("🧹 Local backup deleted after upload")




#Variables
bucket_name="backup-bucket-6525"
key_name= f"backup_{datetime.date.today()}.tar.gz"
source = "C:/Users/ASUS/OneDrive/Desktop/aws-py-project"
destination= "C:/Users/ASUS/OneDrive/Desktop/aws-py-project/backup"


#Calling functions
backup_file_path=backup_file(source,destination)#accepting the path of backuped file 

create_bucket(bucket_name)
show_bucket(s3)
upload_backup(s3,backup_file_path,bucket_name,key_name)
backup_file(source,destination)