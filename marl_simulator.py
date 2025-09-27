# marl_simulator.py
from agents.task_agent import TaskAgent
from agents.resource_agent import ResourceAgent

def simulate_cooperative_agents(blocks, servers, num_licenses):
    """
    Simulates cooperative agents for resource-constrained scheduling:
    - ONE agent per block (each block runs at most once)
    - num_licenses = maximum number of blocks that can run concurrently
    - Blocks are scheduled by priority (lower priority number = higher priority)
    """
    # Create resource agents (one per server)
    resource_agents = [ResourceAgent(s) for s in servers]
    
    # Create ONE task agent per block (critical fix!)
    task_agents = [TaskAgent(block) for block in blocks]
    
    # Sort by priority (ascending order: priority 1 before priority 2, etc.)
    task_agents.sort(key=lambda x: x.priority)
    
    # Track concurrent executions (license constraint)
    running_count = 0
    assigned = []
    pending = []
    
    for agent in task_agents:
        # Check license availability first
        if running_count >= num_licenses:
            pending.append(agent)
            continue
            
        # Try to assign to a server with sufficient resources
        assigned_successfully = False
        for server in resource_agents:
            if agent.assign_to(server):
                assigned.append(agent)
                running_count += 1
                assigned_successfully = True
                break
                
        if not assigned_successfully:
            pending.append(agent)
    
    return assigned, pending, resource_agents