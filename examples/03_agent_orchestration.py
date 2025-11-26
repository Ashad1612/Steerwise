"""Multi-cloud agent orchestration"""

import sys
sys.path.insert(0, r'd:\Unified Project')

import asyncio
from src.agents.orchestrator import Coordinator, Capability
from src.agents.implementations import ComputeAgent, StorageAgent, DatabaseAgent, K8sAgent


async def agent_demo():
    """Run agents to manage cloud resources"""
    print("\n" + "="*50)
    print("AGENTS: Multi-cloud orchestration")
    print("="*50)
    
    # Create orchestrator
    coord = Coordinator()
    
    # Register agents
    compute = ComputeAgent()
    storage = StorageAgent()
    database = DatabaseAgent()
    k8s = K8sAgent()
    
    coord.add(compute)
    coord.add(storage)
    coord.add(database)
    coord.add(k8s)
    
    print("\n✓ Agents registered")
    print(f"  - {compute.id}: {[c.value for c in compute.caps]}")
    print(f"  - {storage.id}: {[c.value for c in storage.caps]}")
    print(f"  - {database.id}: {[c.value for c in database.caps]}")
    print(f"  - {k8s.id}: {[c.value for c in k8s.caps]}")
    
    # Execute workflow
    workflow = {
        "name": "multi-cloud-deploy",
        "steps": [
            {
                "agent": "compute",
                "task": {"vm_id": "prod-vm-1"}
            },
            {
                "agent": "storage",
                "task": {"src": "app.tar", "dst": "s3://bucket/app.tar"}
            },
            {
                "agent": "k8s",
                "task": {"name": "app-service", "replicas": 3}
            }
        ]
    }
    
    print("\n✓ Running workflow...")
    results = await coord.exec(workflow)
    
    for agent_id, result in results.items():
        print(f"\n{agent_id}:")
        for key, val in result.items():
            print(f"  {key}: {val}")


async def main():
    await agent_demo()
    print("\n✓ Orchestration complete")


if __name__ == "__main__":
    asyncio.run(main())
