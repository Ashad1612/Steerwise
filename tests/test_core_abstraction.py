"""Tests for cloud abstraction"""

import sys
sys.path.insert(0, r'd:\Unified Project')

import unittest
from src.core.cloud_abstraction import (
    Cloud, State, Auth, Retry,
    Result, NotAuthorized, CloudError
)
from src.providers.aws_implementation import AWSEC2
from src.providers.azure_implementation import AzureVM
from src.providers.gcp_implementation import GCPCE


class TestAuth(unittest.TestCase):
    """Test security setup"""
    
    def test_valid_aws(self):
        """AWS role works"""
        auth = Auth(aws_role="arn:aws:iam::123456789012:role/Test")
        self.assertTrue(auth.is_valid())
    
    def test_valid_azure(self):
        """Azure identity works"""
        auth = Auth(azure_identity="/subscriptions/sub/...")
        self.assertTrue(auth.is_valid())
    
    def test_valid_gcp(self):
        """GCP service account works"""
        auth = Auth(gcp_service_account="test@project.iam.gserviceaccount.com")
        self.assertTrue(auth.is_valid())
    
    def test_invalid(self):
        """Empty auth fails"""
        auth = Auth()
        self.assertFalse(auth.is_valid())
    
    def test_auth_rejects_vm(self):
        """VM rejects invalid auth"""
        bad_auth = Auth()
        retry = Retry()
        with self.assertRaises(NotAuthorized):
            AWSEC2("i-123", "us-east-1", bad_auth, retry)


class TestCompute(unittest.TestCase):
    """Test VMs"""
    
    def setUp(self):
        self.auth = Auth(aws_role="arn:aws:iam::123456789012:role/Test")
        self.retry = Retry(max_tries=3)
    
    def test_aws_start(self):
        """Start AWS VM"""
        vm = AWSEC2("i-123", "us-east-1", self.auth, self.retry)
        result = vm.start()
        self.assertTrue(result.ok)
        self.assertEqual(result.cloud, Cloud.AWS)
    
    def test_azure_start(self):
        """Start Azure VM"""
        vm = AzureVM("vm-1", "prod-rg", self.auth, self.retry)
        result = vm.start()
        self.assertTrue(result.ok)
        self.assertEqual(result.cloud, Cloud.AZURE)
    
    def test_gcp_start(self):
        """Start GCP instance"""
        vm = GCPCE("inst-1", "us-central1-a", self.auth, self.retry)
        result = vm.start()
        self.assertTrue(result.ok)
        self.assertEqual(result.cloud, Cloud.GCP)
    
    def test_get_metrics(self):
        """Get VM metrics"""
        vm = AWSEC2("i-123", "us-east-1", self.auth, self.retry)
        metrics = vm.metrics()
        self.assertIn("cpu", metrics)
        self.assertIn("memory", metrics)


class TestRetry(unittest.TestCase):
    """Test retry logic"""
    
    def test_defaults(self):
        """Check retry defaults"""
        retry = Retry()
        self.assertEqual(retry.max_tries, 3)
        self.assertEqual(retry.wait_sec, 1.0)
        self.assertTrue(retry.add_jitter)
    
    def test_custom(self):
        """Custom retry settings"""
        retry = Retry(max_tries=5, wait_sec=0.5, add_jitter=False)
        self.assertEqual(retry.max_tries, 5)
        self.assertEqual(retry.wait_sec, 0.5)
        self.assertFalse(retry.add_jitter)


if __name__ == "__main__":
    unittest.main()
