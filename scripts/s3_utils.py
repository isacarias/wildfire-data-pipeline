import boto3
import botocore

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


def upload_txt(s3_client, bucket_name: str, key: str, content: str) -> bool:
    """Upload a text file to an S3 bucket with error handling.

    Args:
        s3_client (boto3.client): The S3 client created using boto3.
        bucket_name (str): Name of the S3 bucket.
        key (str): The full path and filename for the object in S3.
        content (str): The text content to upload.

    Returns:
        bool: True if upload succeeded, False otherwise.
    """
    try:
        response = s3_client.put_object(
            Bucket=bucket_name, 
            Key=key, 
            Body=content)
        
        print(f"✅ Upload successful: {key}, ETag: {response['ETag']}")
        return True
        
    except botocore.exceptions.ClientError as e:
        error_message = e.response['Error']['Message']
        print(f"❌ Upload failed for {key}: {error_message}")
        return False
        
    except Exception as e:
        print(f"❌ An unexpected error occurred: {str(e)}")
        return False