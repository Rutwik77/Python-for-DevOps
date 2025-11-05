"""
This is a script to back up files to an Amazon S3 bucket using the Boto3 library.
Boto3 -> used to do AWS operations in Python.
AWSCLIV2 -> used to configure AWS credentials on local machine.
"""

"""
To configure AWS CLI run following command
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi
"""
import boto3

s3 = boto3.resource('s3')


def show_buckets(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)

def create_bucket(s3, bucket_name, region):
    s3.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={
        'LocationConstraint': region
    })
    print(f'Bucket {bucket_name} created.')

def upload_backup(s3, file_name, bucket_name, key_name):
    data = open(file_name, 'rb')
    s3.Bucket(bucket_name).put_object(Key=key_name, Body=data)
    print(f'File {file_name} uploaded to bucket {bucket_name} successfully.')

bucket_name = 'python-for-devops-bucket3'  # Change to a unique bucket name
region = 'eu-north-1'  # Change to your desired region

file_name = "H:\python-workshop\python-backup\backup_2025-11-04.tar.gz"


# create_bucket(s3, bucket_name, region)
upload_backup(s3, file_name, bucket_name, 'my-1st-backup.tar.gz')

