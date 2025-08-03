from scripts.s3_utils import upload_txt, create_s3_client

# Test entry point (outside Jupyter)

def main():
    s3 = create_s3_client()   # create the client first

    success = upload_txt(
        s3,
        bucket_name="airflow-s3-demo1",
        key="test-folder/main-hello.txt",
        content="Hello from main.py!"
    )

if __name__ == "__main__":
    main()

# To run from terminal: python -m scripts.main
# The -m flag tells Python: “treat this folder as a package”