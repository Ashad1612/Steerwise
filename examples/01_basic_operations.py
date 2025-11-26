"""Basic multi-cloud operations"""

import sys
sys.path.insert(0, r'd:\Unified Project')

from src.core.cloud_abstraction import Cloud, Auth, Retry
from src.providers.aws_implementation import AWSEC2, AWSS3
from src.providers.azure_implementation import AzureVM, AzureBlob
from src.providers.gcp_implementation import GCPCE, GCPGCS

# Setup credentials
auth = Auth(
    aws_role="arn:aws:iam::123456789012:role/CloudAgent",
    encryption_key="arn:aws:kms:us-east-1:key/12345678"
)

# Retry settings
retry = Retry(max_tries=3, wait_sec=1.0)


def compute_demo():
    """Start/stop VMs on any cloud"""
    print("\n" + "="*50)
    print("COMPUTE: Start VMs across clouds")
    print("="*50)
    
    # AWS
    aws_vm = AWSEC2("i-123", "us-east-1", auth, retry)
    print(f"\nAWS: {aws_vm.start()}")
    
    # Azure  
    az_vm = AzureVM("vm-prod-1", "prod-rg", auth, retry)
    print(f"Azure: {az_vm.start()}")
    
    # GCP
    gcp_vm = GCPCE("instance-1", "us-central1-a", auth, retry)
    print(f"GCP: {gcp_vm.start()}")


def storage_demo():
    """Upload files to any cloud"""
    print("\n" + "="*50)
    print("STORAGE: Upload to any cloud")
    print("="*50)
    
    # AWS S3
    s3 = AWSS3("my-bucket", "us-east-1", auth, retry)
    result = s3.upload("local/file.txt", "remote/file.txt")
    print(f"\nAWS S3: {result}")
    
    # Azure Blob
    blob = AzureBlob("container", "prod-rg", auth, retry)
    result = blob.upload("local/file.txt", "remote/file.txt")
    print(f"Azure Blob: {result}")
    
    # GCP GCS
    gcs = GCPGCS("bucket", "us-central1", auth, retry)
    result = gcs.upload("local/file.txt", "remote/file.txt")
    print(f"GCP GCS: {result}")


def main():
    compute_demo()
    storage_demo()
    print("\n✓ All operations completed")


if __name__ == "__main__":
    main()
