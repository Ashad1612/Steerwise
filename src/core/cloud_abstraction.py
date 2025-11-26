"""
Cloud Abstraction Layer

Unified interfaces for AWS, Azure, and GCP.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from enum import Enum
from datetime import datetime
import logging
from contextlib import contextmanager
import time
import random

log = logging.getLogger(__name__)


class Cloud(Enum):
    """Cloud providers we support"""
    AWS = "aws"
    AZURE = "azure"
    GCP = "gcp"


class State(Enum):
    """Resource states (normalized across clouds)"""
    PENDING = "pending"
    RUNNING = "running"
    STOPPED = "stopped"
    STOPPING = "stopping"
    FAILED = "failed"
    UNKNOWN = "unknown"


@dataclass
class Auth:
    """Security credentials - one for each cloud type"""
    aws_role: Optional[str] = None           # IAM role ARN
    azure_identity: Optional[str] = None     # Managed identity
    gcp_service_account: Optional[str] = None  # Service account
    encryption_key: Optional[str] = None
    tags: Dict[str, str] = field(default_factory=dict)
    labels: Dict[str, str] = field(default_factory=dict)
    
    def is_valid(self) -> bool:
        """Check if we have at least one credential"""
        return any([self.aws_role, self.azure_identity, self.gcp_service_account])


@dataclass
class Retry:
    """How to retry failed operations"""
    max_tries: int = 3
    wait_sec: float = 1.0
    max_wait_sec: float = 30.0
    backoff_multiplier: float = 2.0
    add_jitter: bool = True


@dataclass
class Result:
    """Result of an operation"""
    ok: bool
    cloud: Cloud
    resource_id: str
    when: datetime = field(default_factory=datetime.utcnow)
    data: Optional[Dict[str, Any]] = None
    error_msg: Optional[str] = None
    error_code: Optional[str] = None


class CloudError(Exception):
    """Base error for cloud operations"""
    def __init__(self, msg: str, cloud: Cloud, code: str = None):
        self.msg = msg
        self.cloud = cloud
        self.code = code
        super().__init__(msg)


class Throttled(CloudError):
    """Rate limited"""
    pass


class NotAuthorized(CloudError):
    """Auth failed"""
    pass


class NotFound(CloudError):
    """Resource doesn't exist"""
    pass


class VM(ABC):
    """Virtual machine interface - works with EC2, Azure VMs, or GCE instances"""
    
    def __init__(self, vm_id: str, cloud: Cloud, auth: Auth, retry: Retry):
        self.vm_id = vm_id
        self.cloud = cloud
        self.auth = auth
        self.retry = retry
        self._check_auth()
    
    def _check_auth(self) -> None:
        """Ensure auth is set up"""
        if not self.auth.is_valid():
            raise NotAuthorized(f"No credentials for {self.cloud}", self.cloud)
    
    @contextmanager
    def _retry(self, op_name: str):
        """Retry an operation with backoff"""
        attempt = 0
        last_err = None
        
        while attempt < self.retry.max_tries:
            try:
                yield
                return
            except (Throttled, CloudError) as e:
                attempt += 1
                last_err = e
                
                if attempt >= self.retry.max_tries:
                    log.error(f"{op_name} failed after {attempt} attempts")
                    raise
                
                wait = min(
                    self.retry.wait_sec * (self.retry.backoff_multiplier ** (attempt - 1)),
                    self.retry.max_wait_sec
                )
                
                if self.retry.add_jitter:
                    wait += random.uniform(0, wait * 0.1)
                
                log.warning(f"Retrying {op_name} (attempt {attempt}), waiting {wait:.1f}s")
                time.sleep(wait)
        
        raise last_err
    
    @abstractmethod
    def start(self) -> Result:
        """Start the VM"""
        pass
    
    @abstractmethod
    def stop(self) -> Result:
        """Stop the VM"""
        pass
    
    @abstractmethod
    def state(self) -> State:
        """Get current state"""
        pass
    
    @abstractmethod
    def metrics(self) -> Dict[str, Any]:
        """Get CPU, memory, network stats"""
        pass
    
    @abstractmethod
    def terminate(self) -> Result:
        """Delete the VM"""
        pass


class Storage(ABC):
    """Object storage interface - works with S3, Azure Blob, or GCS"""
    
    def __init__(self, bucket_name: str, cloud: Cloud, auth: Auth, retry: Retry):
        self.bucket_name = bucket_name
        self.cloud = cloud
        self.auth = auth
        self.retry = retry
    
    @abstractmethod
    def upload(self, local_path: str, object_path: str, 
               meta: Optional[Dict[str, str]] = None) -> Result:
        """Upload a file"""
        pass
    
    @abstractmethod
    def download(self, object_path: str, local_path: str) -> Result:
        """Download a file"""
        pass
    
    @abstractmethod
    def list(self, prefix: str = "", limit: int = 100) -> List[Dict[str, Any]]:
        """List files"""
        pass
    
    @abstractmethod
    def delete(self, object_path: str) -> Result:
        """Delete a file"""
        pass
    
    @abstractmethod
    def info(self, object_path: str) -> Dict[str, Any]:
        """Get file metadata"""
        pass
    
    @abstractmethod
    def enable_versions(self) -> Result:
        """Turn on versioning"""
        pass


class Database(ABC):
    """Database interface - works with RDS, Azure SQL, or Cloud SQL"""
    
    def __init__(self, db_id: str, cloud: Cloud, auth: Auth, retry: Retry):
        self.db_id = db_id
        self.cloud = cloud
        self.auth = auth
        self.retry = retry
    
    @abstractmethod
    def query(self, sql: str, params: Optional[Dict] = None) -> List[Dict[str, Any]]:
        """Run a query"""
        pass
    
    @abstractmethod
    def backup(self, name: str) -> Result:
        """Create a backup"""
        pass
    
    @abstractmethod
    def restore(self, backup_id: str) -> Result:
        """Restore from backup"""
        pass
    
    @abstractmethod
    def encryption_status(self) -> Dict[str, Any]:
        """Check encryption and compliance"""
        pass


class Cluster(ABC):
    """Kubernetes cluster interface - works with EKS, AKS, or GKE"""
    
    def __init__(self, cluster_id: str, cloud: Cloud, auth: Auth, retry: Retry):
        self.cluster_id = cluster_id
        self.cloud = cloud
        self.auth = auth
        self.retry = retry
    
    @abstractmethod
    def deploy(self, name: str, manifest: Dict[str, Any]) -> Result:
        """Deploy a workload"""
        pass
    
    @abstractmethod
    def info(self) -> Dict[str, Any]:
        """Get cluster details"""
        pass
    
    @abstractmethod
    def scale(self, name: str, replicas: int) -> Result:
        """Scale a workload"""
        pass
    
    @abstractmethod
    def status(self, name: str) -> State:
        """Get workload status"""
        pass
