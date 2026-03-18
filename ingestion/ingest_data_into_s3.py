import boto3
import requests

# Create S3 client (no credentials hardcoded)
s3 = boto3.client("s3")

bucket_name = "deproject1datalake"

for month in range(1, 4):

    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2023-{month:02d}.parquet"
    
    print("Downloading:", url)

    response = requests.get(url)

    filename = url.split("/")[-1]

    s3.put_object(
        Bucket=bucket_name,
        Key=f"raw/batch/{filename}",
        Body=response.content
    )

    print("Uploaded:", filename)