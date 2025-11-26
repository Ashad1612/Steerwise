"""Multi-cloud agent orchestration"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Callable
from enum import Enum
import json
import logging
from abc import ABC, abstractmethod
from datetime import datetime
import asyncio

log = logging.getLogger(__name__)


class Capability(Enum):
    """What agents can do"""
    COMPUTE = "compute"
    STORAGE = "storage"
    DATABASE = "database"
    K8S = "k8s"
    SECURITY = "security"
    COST = "cost"
    BACKUP = "backup"


class State(Enum):
    """Agent states"""
    READY = "ready"
    BUSY = "busy"
    WAITING = "waiting"
    ERROR = "error"
    OFFLINE = "offline"


@dataclass
class Msg:
    """Agent message (MCP protocol)"""
    sender: str
    target: str
    type: str  # "ask", "reply", "alert", "cmd"
    data: Dict[str, Any]
    id: str = field(default_factory=lambda: str(datetime.utcnow().timestamp()))
    when: datetime = field(default_factory=datetime.utcnow)
    priority: int = 5  # 1-10
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict"""
        return {
            "sender": self.sender,
            "target": self.target,
            "type": self.type,
            "data": self.data,
            "id": self.id,
            "when": self.when.isoformat(),
            "priority": self.priority
        }


class Agent(ABC):
    """Base agent for multi-cloud tasks"""
    
    def __init__(self, id: str, caps: List[Capability]):
        self.id = id
        self.caps = caps
        self.state = State.READY
        self.queue: List[Msg] = []
        self.handlers: Dict[str, Callable] = {}
    
    def on(self, msg_type: str, fn: Callable) -> None:
        """Register message handler"""
        self.handlers[msg_type] = fn
        log.info(f"{self.id} handles {msg_type}")
    
    async def recv(self, msg: Msg) -> Optional[Msg]:
        """Process message"""
        log.info(f"{self.id} <- {msg.sender}: {msg.type}")
        
        if msg.type in self.handlers:
            fn = self.handlers[msg.type]
            result = await fn(msg.data) if asyncio.iscoroutinefunction(fn) else fn(msg.data)
            
            return Msg(
                sender=self.id,
                target=msg.sender,
                type="reply",
                data={"ok": True, "result": result},
                id=msg.id
            )
        else:
            log.warning(f"{self.id} no handler for {msg.type}")
            return None
    
    @abstractmethod
    async def work(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Do work"""
        pass


@dataclass
class AgentInfo:
    """Agent metadata for storage"""
    id: str
    type: str
    caps: List[str]
    cloud: str
    status: str = "online"
    last_seen: str = field(default_factory=lambda: datetime.utcnow().isoformat())


class Coordinator:
    """Run workflows across agents"""
    
    def __init__(self):
        self.agents: Dict[str, Agent] = {}
        self.history: List[Dict] = []
    
    def add(self, agent: Agent) -> None:
        """Register agent"""
        self.agents[agent.id] = agent
        log.info(f"Agent registered: {agent.id}")
    
    async def exec(self, flow: Dict[str, Any]) -> Dict[str, Any]:
        """Execute workflow"""
        log.info(f"Starting workflow: {flow.get('name')}")
        results = {}
        
        for step in flow.get("steps", []):
            agent_id = step["agent"]
            task = step["task"]
            
            if agent_id not in self.agents:
                log.error(f"Agent not found: {agent_id}")
                continue
            
            agent = self.agents[agent_id]
            result = await agent.work(task)
            results[agent_id] = result
            
            log.info(f"Step complete: {agent_id}")
        
        return results
    
    async def send(self, msg: Msg) -> Optional[Msg]:
        """Send message between agents"""
        if msg.target not in self.agents:
            log.error(f"Target not found: {msg.target}")
            return None
        
        agent = self.agents[msg.target]
        return await agent.recv(msg)
