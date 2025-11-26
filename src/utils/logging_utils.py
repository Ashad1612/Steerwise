"""Structured logging for cloud operations"""

import logging
import sys
from typing import Optional
from datetime import datetime


class Logger:
    """Simple structured logs"""
    
    def __init__(self, name: str, level: int = logging.INFO):
        self.log = logging.getLogger(name)
        self.log.setLevel(level)
        
        if not self.log.handlers:
            h = logging.StreamHandler(sys.stdout)
            fmt = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            h.setFormatter(fmt)
            self.log.addHandler(h)
    
    def op(self, op: str, cloud: str, res_id: str, status: str, 
           dur: float, err: Optional[str] = None, meta: Optional[dict] = None) -> dict:
        """Log an operation"""
        entry = {
            "time": datetime.utcnow().isoformat(),
            "op": op,
            "cloud": cloud,
            "res_id": res_id,
            "status": status,
            "dur_ms": dur * 1000,
            "err": err,
            "meta": meta or {}
        }
        
        if status == "ok":
            self.log.info(f"{op} {res_id}: ok ({dur:.2f}s)")
        else:
            self.log.error(f"{op} {res_id}: FAIL - {err}")
        
        return entry
    
    def policy(self, policy_id: str, res_id: str, severity: str, action: str) -> None:
        """Log a policy failure"""
        self.log.warning(f"POLICY {policy_id} on {res_id}: {severity} ({action})")
    
    def agent(self, sender: str, recv: str, msg_type: str, corr_id: str) -> None:
        """Log agent message"""
        self.log.debug(f"{sender} -> {recv}: {msg_type} [{corr_id}]")


def get_log(name: str) -> Logger:
    """Get a logger"""
    return Logger(name)
