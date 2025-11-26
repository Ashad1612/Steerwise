"""Tests for compliance"""

import sys
sys.path.insert(0, r'd:\Unified Project')

import unittest
from src.governance.compliance_engine import Policies, default_policies, Action, Severity, PolicyFail


class TestPolicies(unittest.TestCase):
    """Test compliance policies"""
    
    def setUp(self):
        self.engine = Policies()
    
    def test_add_policy(self):
        """Add a policy"""
        policies = default_policies()
        for policy in policies:
            self.engine.add(policy)
        self.assertEqual(len(self.engine.rules), 6)
    
    def test_compliant_resource(self):
        """Resource passes all checks"""
        for policy in default_policies():
            self.engine.add(policy)
        
        good = {
            "id": "db-prod-1",
            "encrypted": True,
            "public": False,
            "tags": {"owner": "alice", "cost-center": "eng"},
            "network": "private",
            "audit_logs": True,
            "tls_version": "1.2"
        }
        
        fails = self.engine.check(good)
        self.assertEqual(len(fails), 0)
    
    def test_fails_encryption(self):
        """Encryption failure blocks"""
        for policy in default_policies():
            self.engine.add(policy)
        
        bad = {
            "id": "db-1",
            "encrypted": False,
            "public": False,
            "tags": {"owner": "alice", "cost-center": "eng"},
            "network": "private",
            "audit_logs": True,
            "tls_version": "1.2"
        }
        
        with self.assertRaises(PolicyFail):
            self.engine.check(bad)
    
    def test_fails_public(self):
        """Public access failure blocks"""
        for policy in default_policies():
            self.engine.add(policy)
        
        bad = {
            "id": "storage-1",
            "encrypted": True,
            "public": True,
            "tags": {"owner": "alice", "cost-center": "eng"},
            "network": "private",
            "audit_logs": True,
            "tls_version": "1.2"
        }
        
        with self.assertRaises(PolicyFail):
            self.engine.check(bad)
    
    def test_auto_fix(self):
        """Network auto-remediation"""
        for policy in default_policies():
            self.engine.add(policy)
        
        res = {
            "id": "vm-1",
            "encrypted": True,
            "public": False,
            "tags": {"owner": "alice", "cost-center": "eng"},
            "network": "public",  # Bad!
            "audit_logs": True,
            "tls_version": "1.2"
        }
        
        self.assertEqual(res["network"], "public")
        self.engine.check(res)
        self.assertEqual(res["network"], "private")
    
    def test_missing_tags(self):
        """Missing tags fail"""
        for policy in default_policies():
            self.engine.add(policy)
        
        res = {
            "id": "db-1",
            "encrypted": True,
            "public": False,
            "tags": {"env": "prod"},  # Missing owner and cost-center
            "network": "private",
            "audit_logs": True,
            "tls_version": "1.2"
        }
        
        fails = self.engine.check(res)
        # Should have at least the tag failure
        tag_fails = [f for f in fails if "tag" in f["name"].lower()]
        self.assertGreater(len(tag_fails), 0)


if __name__ == "__main__":
    unittest.main()
