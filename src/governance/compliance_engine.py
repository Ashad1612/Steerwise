"""DevSecOps - Keep your cloud secure"""

from dataclasses import dataclass
from typing import Dict, List, Any, Callable, Optional
from enum import Enum
import logging
from datetime import datetime

log = logging.getLogger(__name__)


class Severity(Enum):
    """How bad is it?"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class Action(Enum):
    """What to do about it"""
    BLOCK = "block"           # Stop everything
    WARN = "warn"             # Just complain
    FIX = "fix"               # Auto-remediate
    LOG = "log"               # Track it


@dataclass
class Policy:
    """A compliance rule"""
    id: str
    name: str
    description: str
    severity: Severity
    action: Action
    check: Callable[[Dict[str, Any]], bool]      # Returns True if ok
    fix: Optional[Callable[[Dict[str, Any]], None]] = None


class PolicyFail(Exception):
    """Compliance failure"""
    pass


class Policies:
    """Run compliance checks against resources"""
    
    def __init__(self):
        self.rules: List[Policy] = []
        self.fails: List[Dict[str, Any]] = []
    
    def add(self, policy: Policy) -> None:
        """Add a rule"""
        self.rules.append(policy)
        log.info(f"Added policy: {policy.name}")
    
    def check(self, resource: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Check resource against all rules"""
        fails = []
        
        for policy in self.rules:
            try:
                ok = policy.check(resource)
                
                if not ok:
                    fail = {
                        "id": policy.id,
                        "name": policy.name,
                        "resource": resource.get("id"),
                        "severity": policy.severity.value,
                        "action": policy.action.value,
                        "time": datetime.utcnow().isoformat()
                    }
                    fails.append(fail)
                    self.fails.append(fail)
                    
                    if policy.action == Action.BLOCK:
                        log.error(f"BLOCKED: {policy.name}")
                        raise PolicyFail(f"Policy blocked: {policy.name}")
                    
                    elif policy.action == Action.FIX and policy.fix:
                        log.info(f"Fixing: {policy.name}")
                        policy.fix(resource)
                    
                    else:
                        log.warning(f"Policy failed: {policy.name}")
            
            except PolicyFail:
                raise
            except Exception as e:
                log.error(f"Error checking {policy.name}: {e}")
        
        return fails
    
    def get_fails(self) -> List[Dict[str, Any]]:
        """Get all failures"""
        return self.fails
    
    def clear_fails(self) -> None:
        """Clear history"""
        self.fails.clear()


def default_policies() -> List[Policy]:
    """Standard cloud security rules"""
    
    def fix_network(resource: Dict) -> None:
        """Make it private"""
        resource["network"] = "private"
        log.info(f"Fixed network for {resource.get('id')}")
    
    return [
        Policy(
            id="enc-001",
            name="Encryption at Rest",
            description="Everything must be encrypted",
            severity=Severity.CRITICAL,
            action=Action.BLOCK,
            check=lambda r: r.get("encrypted", False),
        ),
        
        Policy(
            id="iam-001",
            name="No Public Access",
            description="Nothing public on the internet",
            severity=Severity.CRITICAL,
            action=Action.BLOCK,
            check=lambda r: not r.get("public", False),
        ),
        
        Policy(
            id="tag-001",
            name="Required Tags",
            description="Tag everything - owner, cost-center, env",
            severity=Severity.HIGH,
            action=Action.WARN,
            check=lambda r: all(t in r.get("tags", {}) for t in ["owner", "cost-center"]),
        ),
        
        Policy(
            id="net-001",
            name="Private Network",
            description="Use private networks only",
            severity=Severity.HIGH,
            action=Action.FIX,
            check=lambda r: r.get("network") == "private",
            fix=fix_network,
        ),
        
        Policy(
            id="aud-001",
            name="Audit Logging",
            description="Turn on audit logs",
            severity=Severity.HIGH,
            action=Action.WARN,
            check=lambda r: r.get("audit_logs", False),
        ),
        
        Policy(
            id="tls-001",
            name="TLS 1.2+",
            description="Only TLS 1.2 or higher",
            severity=Severity.HIGH,
            action=Action.BLOCK,
            check=lambda r: r.get("tls_version", "1.0") >= "1.2",
        ),
    ]
