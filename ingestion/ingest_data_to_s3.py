'''
import requests
import boto3

# Dataset URL
url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2023-01.parquet"

# Download dataset
response = requests.get(url)

with open("taxi.parquet", "wb") as f:
    f.write(response.content)

print("Downloaded dataset")

# Upload to S3
s3 = boto3.client(
    's3',
    aws_access_key_id='AKIAYIEWOBLGYCJIPHFJ',
    aws_secret_access_key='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'
)

s3.upload_file(
    "taxi.parquet",
    "deproject1datalake",
    "raw/batch/taxi.parquet"
)

print("Uploaded to S3 successfully")
'''

import boto3
import requests

s3 = boto3.client(
    's3',
    aws_access_key_id='AKIAYIEWOBLGYCJIPHFJ',
    aws_secret_access_key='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'
)

for month in range(1,4):
    
    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2023-{month:02d}.parquet"
    
    print("Downloading:", url)

    response = requests.get(url)

    filename = url.split("/")[-1]

    s3.put_object(
        Bucket="deproject1datalake",
        Key=f"raw/batch/{filename}",
        Body=response.content
    )

    print("Uploaded:", filename)