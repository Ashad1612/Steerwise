# Quick Start Guide

## 🚀 5-Minute Setup

### 1. Install Dependencies

```bash
cd "d:\Unified Project"
pip install -r requirements.txt
```

### 2. Run First Example

```bash
python examples/01_basic_operations.py
```

**Expected Output**:
```
============================================================
MULTI-CLOUD UNIFIED ARCHITECTURE - EXAMPLES
============================================================

============================================================
EXAMPLE 1: Unified Compute Operations
============================================================

--- AWS ---
Starting instance: i-1234567890
Success: True
State: running
CPU: 45.2%
Memory: 60.5%

--- AZURE ---
Starting instance: prod-vm-001
Success: True
State: running
CPU: 48.1%
Memory: 62.3%

--- GCP ---
Starting instance: instance-prod-001
Success: True
State: running
CPU: 42.7%
Memory: 58.9%

...
```

### 3. Test Compliance

```bash
python examples/02_compliance_governance.py
```

### 4. Run Agent Orchestration

```bash
python examples/03_agent_orchestration.py
```

## 📖 Common Tasks

### Task 1: Create a Compute Instance

```python
from src.core import CloudProvider, SecurityContext, RetryPolicy
from src.providers import AWSComputeInstance

# Setup
security_context = SecurityContext(
    role_arn="arn:aws:iam::123456789012:role/MyRole"
)
retry_policy = RetryPolicy()

# Create instance
compute = AWSComputeInstance(
    instance_id="i-123456",
    region="us-east-1",
    security_context=security_context,
    retry_policy=retry_policy
)

# Operate
result = compute.start()
print(f"Instance started: {result.success}")
print(f"Current state: {compute.get_state().value}")
print(f"Metrics: {compute.get_metrics()}")
```

### Task 2: Check Compliance

```python
from src.governance import ComplianceEngine, create_default_policies

# Setup
engine = ComplianceEngine()
for policy in create_default_policies():
    engine.register_policy(policy)

# Check resource
resource = {
    "id": "instance-001",
    "encryption_enabled": True,
    "public_access": False,
    "tags": {"owner": "team", "cost-center": "eng"},
    "network_type": "private",
    "audit_logging_enabled": True,
    "min_tls_version": "1.2"
}

violations = engine.evaluate_resource(resource)
print(f"Compliant: {len(violations) == 0}")
```

### Task 3: Multi-Cloud Workflow

```python
import asyncio
from src.agents import ComputeAgent, MultiCloudOrchestrator

async def main():
    # Setup orchestrator
    orchestrator = MultiCloudOrchestrator()
    
    # Register agents
    aws_compute = ComputeAgent("compute-aws", "aws")
    azure_compute = ComputeAgent("compute-azure", "azure")
    
    orchestrator.register_agent(aws_compute)
    orchestrator.register_agent(azure_compute)
    
    # Define workflow
    workflow = {
        "name": "start_instances",
        "steps": [
            {
                "agent_id": "compute-aws",
                "task": {"action": "start", "instance_id": "i-prod"}
            },
            {
                "agent_id": "compute-azure",
                "task": {"action": "start", "instance_id": "vm-prod"}
            }
        ]
    }
    
    # Execute
    result = await orchestrator.execute_workflow(workflow)
    print(f"Workflow completed: {result['workflow_id']}")
    print(f"Steps: {len(result['steps'])}")

asyncio.run(main())
```

### Task 4: Use Different Cloud Providers

```python
from src.core import SecurityContext, RetryPolicy
from src.providers import (
    AWSComputeInstance, 
    AzureComputeInstance, 
    GCPComputeInstance
)

# AWS
aws_ctx = SecurityContext(
    role_arn="arn:aws:iam::123456789012:role/Role"
)
aws = AWSComputeInstance("i-123", "us-east-1", aws_ctx, RetryPolicy())

# Azure
azure_ctx = SecurityContext(managed_identity="test-identity")
azure = AzureComputeInstance("vm-123", "rg-prod", azure_ctx, RetryPolicy())

# GCP
gcp_ctx = SecurityContext(
    service_account="test@project.iam.gserviceaccount.com"
)
gcp = GCPComputeInstance("instance-123", "project", "us-central1-a", 
                         gcp_ctx, RetryPolicy())

# Use unified interface
for compute in [aws, azure, gcp]:
    compute.start()
    state = compute.get_state()
    print(f"{compute.provider.value}: {state.value}")
```

### Task 5: Handle Errors Gracefully

```python
from src.core import (
    ThrottledException, 
    AuthorizationException,
    ResourceNotFoundException
)

try:
    compute.start()
except ThrottledException:
    print("Rate limited - retrying automatically")
except AuthorizationException:
    print("Permission denied - check credentials")
except ResourceNotFoundException:
    print("Instance not found")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## 🧪 Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_core_abstraction.py -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html

# Run specific test
python -m pytest tests/test_core_abstraction.py::TestSecurityContext::test_valid_aws_context -v
```

## 🔧 Configuration

### Environment Variables

```bash
# Cloud regions
export AWS_REGION=us-east-1
export AZURE_REGION=eastus
export GCP_REGION=us-central1

# Retry policy
export MAX_RETRIES=3
export INITIAL_DELAY=1.0

# Database
export DB_HOST=localhost
export DB_PORT=5432

# Environment
export ENVIRONMENT=development  # or production, testing
```

### Via config.py

```python
from config import get_config

config = get_config()
print(config.AWS_REGION)
print(config.LOG_LEVEL)
print(config.MAX_RETRIES)
```

## 📚 Documentation

- **Architecture**: See `docs/ARCHITECTURE.md` for detailed design
- **README**: See `README.md` for full documentation
- **Examples**: See `examples/` directory for more examples
- **Tests**: See `tests/` directory for usage patterns

## 🐛 Troubleshooting

### Import Errors

```python
# Make sure project is in Python path
import sys
sys.path.insert(0, r'd:\Unified Project')

from src.core import CloudProvider
```

### Module Not Found

```bash
# Install in development mode
pip install -e .
```

### Test Failures

```bash
# Run with verbose output
python -m pytest tests/ -vv -s

# See full error traces
python -m pytest tests/ --tb=long
```

## 📝 Next Steps

1. ✅ Run examples to understand architecture
2. ✅ Read ARCHITECTURE.md for design details
3. ✅ Run tests to verify functionality
4. ✅ Adapt examples for your use cases
5. ✅ Deploy to your cloud environment
6. ✅ Integrate with your CI/CD pipeline

## 💡 Key Concepts

- **Unified Abstraction Layer**: Single interface for all clouds
- **Security Context**: Mandatory credentials/identity
- **Retry Policy**: Exponential backoff for failures
- **Compliance Engine**: Policy-as-code enforcement
- **Agent Orchestration**: Async, event-driven automation
- **MCP Protocol**: Multi-cloud protocol for agent communication

## 🆘 Getting Help

- Check example files in `examples/` directory
- Read inline code comments in `src/` directory
- Review test cases in `tests/` directory
- Consult provider documentation (AWS, Azure, GCP)

## 📦 Project Structure Quick Reference

```
src/
├── core/               # Unified interfaces
├── providers/          # AWS, Azure, GCP implementations
├── governance/         # Compliance policies
├── agents/             # MCP orchestration
└── utils/              # Helpers & error handling

examples/              # Usage examples
tests/                 # Unit tests
docs/                  # Architecture documentation
```

---

**Ready to build multi-cloud applications! 🚀**
