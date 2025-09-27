# main.py
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from marl_simulator import simulate_cooperative_agents
from ollama_interface import explain_schedule
from scheduler_or_tools import read_blocks, read_servers  # Reuse your functions

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <num_licenses>")
        sys.exit(1)
    
    num_licenses = int(sys.argv[1])
    
    # Load data
    blocks = read_blocks("data/instance_count.csv")
    servers = read_servers("data/server_data.csv")
    
    print("=== Cooperative MARL-like Agent Scheduler ===")
    print(f"Licenses: {num_licenses}")
    for s in servers:
        print(f"Server '{s['name']}': {s['cpu_cores']} CPU, {s['memory']} GB RAM")
    
    # Run agent simulation
    assigned, pending, resource_agents = simulate_cooperative_agents(
        blocks, servers, num_licenses
    )
    
    # Print results
    print("\n? ASSIGNED TASKS:")
    for agent in assigned:
        print(f"  - {agent.name} (Priority {agent.priority}) on {agent.assigned_server}")
    
    print("\n? PENDING TASKS:")
    for agent in pending:
        print(f"  - {agent.name} (Priority {agent.priority})")
    
    print("\n?? SERVER UTILIZATION:")
    for server in resource_agents:
        cpu_used = server.total_cpu - server.available_cpu
        mem_used = server.total_memory - server.available_memory
        print(f"  - {server.name}: CPU {cpu_used}/{server.total_cpu}, Mem {mem_used}/{server.total_memory} GB")
    
    # Get Ollama explanation
    print("\n?? OLLAMA EXPLANATION:")
    explanation = explain_schedule(assigned, pending, servers)
    print(explanation)

if __name__ == "__main__":
    main()