"""Compliance and security policies"""

import sys
sys.path.insert(0, r'd:\Unified Project')

from src.core.cloud_abstraction import Auth, Retry
from src.governance.compliance_engine import Policies, default_policies, Action

# Setup
auth = Auth(aws_role="arn:aws:iam::123456789012:role/Agent")
retry = Retry(max_tries=3)


def compliance_demo():
    """Check and fix compliance issues"""
    print("\n" + "="*50)
    print("COMPLIANCE: Check resources")
    print("="*50)
    
    # Create policy engine
    engine = Policies()
    
    # Add default policies
    for policy in default_policies():
        engine.add(policy)
    
    # Good resource (compliant)
    good = {
        "id": "prod-db-1",
        "encrypted": True,
        "public": False,
        "tags": {"owner": "alice", "cost-center": "eng"},
        "network": "private",
        "audit_logs": True,
        "tls_version": "1.2"
    }
    
    print("\nChecking GOOD resource...")
    fails = engine.check(good)
    print(f"  Failures: {len(fails)}")
    if not fails:
        print("  ✓ All policies passed")
    
    # Bad resource (non-compliant)
    bad = {
        "id": "prod-store-1",
        "encrypted": False,
        "public": True,
        "tags": {"env": "prod"},
        "network": "public",
        "audit_logs": False,
        "tls_version": "1.0"
    }
    
    print("\nChecking BAD resource...")
    fails = engine.check(bad)
    print(f"  Failures: {len(fails)}")
    for fail in fails:
        print(f"    - {fail['name']} ({fail['severity']}): {fail['action']}")


def auto_fix_demo():
    """Auto-remediate issues"""
    print("\n" + "="*50)
    print("AUTO-FIX: Remediate issues")
    print("="*50)
    
    engine = Policies()
    for policy in default_policies():
        engine.add(policy)
    
    resource = {
        "id": "vm-123",
        "encrypted": True,
        "public": False,
        "tags": {"owner": "bob", "cost-center": "ops"},
        "network": "public",  # Wrong!
        "audit_logs": True,
        "tls_version": "1.2"
    }
    
    print(f"\nBefore: network = {resource['network']}")
    
    # Check and fix
    fails = engine.check(resource)
    
    print(f"After:  network = {resource['network']}")
    print(f"Issues: {len(fails)}")


def main():
    compliance_demo()
    auto_fix_demo()
    print("\n✓ Compliance checks complete")


if __name__ == "__main__":
    main()
