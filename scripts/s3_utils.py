import boto3
import botocore
import logging
from datetime import datetime



# Logger (need for more granular logs in Airflow UI)
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)



# All S3-related helper functions

def create_s3_client(profile_name: str = "airflow-s3-user", region: str = "us-east-2"):
    """Create an S3 client using a named AWS profile.

    Args:
        profile_name (str): The AWS profile to use (from ~/.aws/credentials).
        region (str): AWS region where the bucket is located.

    Returns:
        boto3.client: An S3 client object that can interact with AWS S3.
    """
    session = boto3.Session(profile_name=profile_name)
    return session.client("s3", region_name=region)



def generate_s3_uid(prefix: str, extension: str) -> str:
    """Generate a timestamped S3 object uid/key

    Args:
        prefix (str): File prefix, usually describing the dataset (e.g., "wildfires").
        extension (str): File extension ("csv", "json").

    Returns:
        str: Timestamped object key like 'wildfires_20250803_211030.csv'.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}_{timestamp}.{extension}"



def upload_csv(s3_client: boto3.client, bucket_name: str, csv_data: str, prefix: str = "raw_data") -> str:
    """Upload raw CSV string content to an S3 bucket.

    Args:
        s3_client (boto3.client): A boto3 S3 client instance created with create_s3_client().
        bucket_name (str): Name of the target S3 bucket.
        csv_data (str): CSV content as a string.
        prefix (str, optional): Prefix for the filename in S3. Defaults to "raw_data".

    Returns:
        str: The S3 object uid if the upload is successful, or an empty string if it fails.
    """
    uid = generate_s3_uid(prefix, "csv")
    try:
        response = s3_client.put_object(
            Bucket=bucket_name,
            Key=uid,
            Body=csv_data.encode("utf-8"),
            ContentType="text/csv"
        )
        logger.info(f"✅ CSV uploaded: s3://{bucket_name}/{uid}, ETag: {response['ETag']}")
        return uid
        
    except botocore.exceptions.ClientError as e:
        logger.error(f"❌ AWS ClientError uploading CSV: {e.response['Error']['Message']}")
        return ""
        
    except Exception as e:
        logger.error(f"❌ Unexpected error uploading CSV: {str(e)}")
        return ""



def upload_json(s3_client: boto3.client, bucket_name: str, json_data: str, prefix: str = "raw_data") -> str:
    """Upload raw JSON string content to an S3 bucket.

    Args:
        s3_client (boto3.client): A boto3 S3 client instance created with create_s3_client().
        bucket_name (str): Name of the target S3 bucket.
        json_data (str): JSON content as a string.
        prefix (str, optional): Prefix for the filename in S3. Defaults to "raw_data".

    Returns:
        str: The S3 object uid if the upload is successful, or an empty string if it fails.
    """
    uid = generate_s3_uid(prefix, "json")
    try:
        response = s3_client.put_object(
            Bucket=bucket_name,
            Key=uid,
            Body=json_data.encode("utf-8"),
            ContentType="application/json"
        )
        logger.info(f"✅ JSON uploaded: s3://{bucket_name}/{uid}, ETag: {response['ETag']}")
        return uid
        
    except botocore.exceptions.ClientError as e:
        logger.error(f"❌ AWS ClientError uploading JSON: {e.response['Error']['Message']}")
        return ""
        
    except Exception as e:
        logger.error(f"❌ Unexpected error uploading JSON: {str(e)}")
        return ""



# TEST UPLOAD FN
def upload_txt(s3_client, bucket_name: str, content: str, prefix: str = "raw_data") -> bool:
    """Upload a text file to an S3 bucket with error handling.

    Args:
        s3_client (boto3.client): The S3 client created using boto3.
        bucket_name (str): Name of the S3 bucket.
        prefix (str, optional): Prefix for the filename in S3. Defaults to "raw_data".
        content (str): The text content to upload.

    Returns:
        bool: True if upload succeeded, False otherwise.
    """
    uid = generate_s3_uid(prefix, "txt")
    try:
        response = s3_client.put_object(
            Bucket=bucket_name, 
            Key=uid, 
            Body=content)
        logger.info(f"✅ JSON uploaded: s3://{bucket_name}/{uid}, ETag: {response['ETag']}")
        return uid
        
    except botocore.exceptions.ClientError as e:
        logger.error(f"❌ AWS ClientError uploading txt: {e.response['Error']['Message']}")
        return ""
        
    except Exception as e:
        logger.error(f"❌ Unexpected error uploading txt: {str(e)}")
        return ""


