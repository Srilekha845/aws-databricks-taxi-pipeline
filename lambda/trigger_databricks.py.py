import json
import urllib3
import os

http = urllib3.PoolManager()

def lambda_handler(event, context):

    url = os.environ["DATABRICKS_URL"]
    token = os.environ["DATABRICKS_TOKEN"]
    job_id = os.environ["JOB_ID"]

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "job_id": int(job_id)
    }

    response = http.request(
        "POST",
        url,
        headers=headers,
        body=json.dumps(payload)
    )

    return {
        "statusCode": 200,
        "body": response.data.decode("utf-8")
    }