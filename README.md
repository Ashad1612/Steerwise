# Unified Multi-Cloud Architecture

A production-ready, enterprise-grade abstraction layer for unified management of AWS, Azure, and GCP cloud resources with built-in DevSecOps, compliance automation, and agent-based orchestration.

## 🎯 Key Features

### 1. **Unified Abstractions**
- Single interface for compute, storage, databases, and Kubernetes across all cloud providers
- Provider-agnostic resource models and operations
- Automatic state normalization (AWS → Azure → GCP)
- Error normalization to unified exception hierarchy

### 2. **DevSecOps & Compliance**
- Policy-as-code framework for security governance
- Real-time compliance policy evaluation
- Automatic remediation capabilities
- Built-in audit logging and tracking
- Support for CIS, PCI-DSS, HIPAA compliance frameworks

### 3. **Agent-Based Orchestration**
- Multi-Cloud Protocol (MCP) for agent communication
- Asynchronous, event-driven architecture
- Cross-cloud workflow automation
- Agent-to-Agent (A2A) coordination
- SQL-based metadata management

### 4. **Enterprise-Grade Features**
- Exponential backoff retry logic with jitter
- Structured logging and monitoring
- Security context validation (RBAC)
- Encryption-first design
- Operation audit trails

## 🏗️ Architecture

```
┌────────────────────────────────────────────────────────────┐
│              Orchestration Layer                            │
│  - Multi-Cloud Workflows                                   │
│  - Task Scheduling                                         │
│  - Agent Coordination                                      │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│              Agent Layer (MCP Protocol)                     │
│  - Compute Agent                                           │
│  - Storage Agent                                           │
│  - Database Agent                                          │
│  - Kubernetes Agent                                        │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│         Governance & Compliance Layer                      │
│  - Policy Engine                                           │
│  - Compliance Validation                                   │
│  - Remediation                                             │
│  - Audit Logging                                           │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│         Unified Abstraction Layer (UAL)                    │
│  ┌──────────────┬──────────────┬──────────────────────┐   │
│  │ Compute      │ Storage      │ Database | K8s       │   │
│  │ Instances    │ (S3/Blob)    │                      │   │
│  └──────────────┴──────────────┴──────────────────────┘   │
│  - Unified interfaces (ABC)                                │
│  - Error normalization                                     │
│  - Retry logic                                             │
│  - Operation results                                       │
└────────────────────────────────────────────────────────────┘
                          ↓
┌────────────────────────────────────────────────────────────┐
│         Provider Implementations                           │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐             │
│  │    AWS    │  │   Azure   │  │    GCP    │             │
│  │ EC2 | S3  │  │ VM | Blob │  │ GCE | GCS │             │
│  │ RDS | EKS │  │SQL | AKS  │  │ CloudSQL  │             │
│  └───────────┘  └───────────┘  └───────────┘             │
└────────────────────────────────────────────────────────────┘
```

## 📦 Project Structure

```
Unified Project/
├── src/
│   ├── core/                    # Core abstraction layer
│   │   ├── cloud_abstraction.py # Base interfaces & models
│   │   └── __init__.py
│   ├── providers/               # Provider implementations
│   │   ├── aws_implementation.py
│   │   ├── azure_implementation.py
│   │   ├── gcp_implementation.py
│   │   └── __init__.py
│   ├── governance/              # Compliance & policies
│   │   ├── compliance_engine.py
│   │   └── __init__.py
│   ├── agents/                  # Agent orchestration
│   │   ├── orchestrator.py
│   │   ├── implementations.py
│   │   └── __init__.py
│   ├── utils/                   # Utilities
│   │   ├── error_handler.py
│   │   ├── logging_utils.py
│   │   └── __init__.py
│   └── __init__.py
├── tests/                       # Unit tests
│   ├── test_core_abstraction.py
│   └── test_governance.py
├── examples/                    # Usage examples
│   ├── 01_basic_operations.py
│   ├── 02_compliance_governance.py
│   └── 03_agent_orchestration.py
├── docs/                        # Documentation
│   └── ARCHITECTURE.md
├── config.py                    # Configuration
├── requirements.txt             # Dependencies
├── setup.py                     # Package setup
└── README.md                    # This file
```

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourorg/unified-multi-cloud.git
cd Unified\ Project

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Basic Usage

```python
from src.core.cloud_abstraction import CloudProvider, SecurityContext, RetryPolicy
from src.providers import AWSComputeInstance, AzureComputeInstance, GCPComputeInstance

# Setup security context
security_context = SecurityContext(
    role_arn="arn:aws:iam::123456789012:role/CloudAgent",
    tags={"environment": "production"},
    compliance_labels={"pci-dss": "true"}
)

retry_policy = RetryPolicy(max_attempts=3, initial_delay=1.0)

# Create AWS instance
aws_compute = AWSComputeInstance(
    instance_id="i-1234567890",
    region="us-east-1",
    security_context=security_context,
    retry_policy=retry_policy
)

# Use unified interface
result = aws_compute.start()
state = aws_compute.get_state()
metrics = aws_compute.get_metrics()
```

### Compliance Checking

```python
from src.governance import ComplianceEngine, create_default_policies

# Initialize compliance engine
engine = ComplianceEngine()

# Register policies
for policy in create_default_policies():
    engine.register_policy(policy)

# Evaluate resource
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
print(f"Violations: {len(violations)}")
```

### Multi-Cloud Orchestration

```python
import asyncio
from src.agents import ComputeAgent, StorageAgent, MultiCloudOrchestrator

async def deploy_application():
    # Create orchestrator
    orchestrator = MultiCloudOrchestrator()
    
    # Register agents
    aws_compute = ComputeAgent("agent-compute-aws", "aws")
    aws_storage = StorageAgent("agent-storage-aws", "aws")
    
    orchestrator.register_agent(aws_compute)
    orchestrator.register_agent(aws_storage)
    
    # Execute workflow
    workflow = {
        "name": "deploy_app",
        "steps": [
            {
                "agent_id": "agent-compute-aws",
                "task": {"action": "start", "instance_id": "i-prod-001"}
            },
            {
                "agent_id": "agent-storage-aws",
                "task": {"action": "upload", "bucket": "app", "key": "config.json"}
            }
        ]
    }
    
    result = await orchestrator.execute_workflow(workflow)
    return result

# Run workflow
asyncio.run(deploy_application())
```

## 📋 Core Components

### 1. Security Context
```python
SecurityContext(
    role_arn="AWS IAM role",              # AWS
    managed_identity="Azure identity",     # Azure
    service_account="GCP service account", # GCP
    encryption_key="KMS key",
    tags={"key": "value"},
    compliance_labels={"pci-dss": "true"}
)
```

### 2. Retry Policy
```python
RetryPolicy(
    max_attempts=3,
    initial_delay=1.0,
    max_delay=30.0,
    exponential_base=2.0,
    jitter=True,
    retryable_errors=["Throttled", "ServiceUnavailable"]
)
```

### 3. Unified Interfaces
- **UnifiedComputeInstance**: EC2, VMs, Compute Engine
- **UnifiedStorage**: S3, Blob Storage, Cloud Storage
- **UnifiedDatabase**: RDS, SQL Database, Cloud SQL
- **UnifiedKubernetesCluster**: EKS, AKS, GKE

### 4. Compliance Policies
- Encryption at Rest (CRITICAL)
- Public Access Prevention (CRITICAL)
- Mandatory Tags (HIGH)
- Network Isolation (HIGH)
- Audit Logging (HIGH)
- TLS 1.2 Minimum (HIGH)

## 🔐 Security Features

- **Authentication**: OIDC/OAuth 2.0 with MFA
- **Authorization**: RBAC with attribute-based policies
- **Encryption**: AES-256 (data at rest), TLS 1.2+ (in transit)
- **Audit**: All operations logged with correlation IDs
- **Compliance**: Real-time policy enforcement
- **Secrets**: External secret management integration

## 📊 Database Schema

### Agent Metadata Table
```sql
CREATE TABLE agent_metadata (
    agent_id VARCHAR(255) PRIMARY KEY,
    agent_name VARCHAR(255),
    provider VARCHAR(50),
    capabilities JSON,
    status VARCHAR(50),
    health_score FLOAT,
    last_heartbeat TIMESTAMP,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    configuration JSON
);
```

### Operation Results Table
```sql
CREATE TABLE operation_results (
    id VARCHAR(255) PRIMARY KEY,
    provider VARCHAR(50),
    resource_id VARCHAR(255),
    success BOOLEAN,
    operation_type VARCHAR(100),
    timestamp TIMESTAMP,
    error_code VARCHAR(100),
    error_message TEXT,
    metadata JSON,
    correlation_id VARCHAR(255)
);
```

### Compliance Violations Table
```sql
CREATE TABLE compliance_violations (
    id VARCHAR(255) PRIMARY KEY,
    policy_id VARCHAR(255),
    resource_id VARCHAR(255),
    severity VARCHAR(50),
    action VARCHAR(50),
    timestamp TIMESTAMP,
    remediated BOOLEAN,
    remediation_timestamp TIMESTAMP
);
```

## 🧪 Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html

# Run specific test file
python -m pytest tests/test_core_abstraction.py -v
```

## 📚 Examples

### Example 1: Basic Operations
```bash
python examples/01_basic_operations.py
```

### Example 2: Compliance Governance
```bash
python examples/02_compliance_governance.py
```

### Example 3: Agent Orchestration
```bash
python examples/03_agent_orchestration.py
```

## 🔧 Configuration

Set environment variables:

```bash
# Cloud Provider Regions
export AWS_REGION=us-east-1
export AZURE_REGION=eastus
export GCP_REGION=us-central1
export GCP_PROJECT_ID=my-project

# Database
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=unified_cloud
export DB_USER=postgres
export DB_PASSWORD=secret

# Retry Policy
export MAX_RETRIES=3
export INITIAL_DELAY=1.0
export MAX_DELAY=30.0

# Security
export ENABLE_COMPLIANCE_CHECKS=true
export ENABLE_AUDIT_LOGGING=true

# Environment
export ENVIRONMENT=production  # development, testing, production
```

## 📈 Performance Considerations

- **Horizontal Scaling**: Add agents for specific cloud providers or services
- **Message Bus**: Upgrade from in-memory to Kafka/RabbitMQ for high-volume workflows
- **Database**: Implement read replicas for frequently accessed metadata
- **Caching**: Add Redis for resource state caching
- **Batching**: Combine operations to reduce API calls

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🆘 Support

- 📖 [Architecture Documentation](docs/ARCHITECTURE.md)
- 🐛 [Issue Tracker](https://github.com/yourorg/unified-multi-cloud/issues)
- 💬 [Discussions](https://github.com/yourorg/unified-multi-cloud/discussions)

## 🎓 Additional Resources

- [AWS SDK Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Azure SDK Documentation](https://learn.microsoft.com/en-us/python/azure/)
- [GCP Python Client Libraries](https://cloud.google.com/python/docs/reference)
- [Kubernetes Python Client](https://github.com/kubernetes-client/python)

---

**Built with ❤️ for multi-cloud engineering teams**
