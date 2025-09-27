# agents/task_agent.py
import math

# agents/task_agent.py
class TaskAgent:
    def __init__(self, block_data):
        self.name = block_data['name']
        self.cpu = block_data['cpu']
        self.memory = block_data['memory']
        self.runtime = block_data['runtime']
        self.priority = block_data['priority']  # Lower number = higher priority
        self.assigned_server = None
        self.is_assigned = False

    def can_run_on(self, server):
        """Check if this task can run on the given server."""
        return (
            self.cpu <= server.available_cpu and
            self.memory <= server.available_memory
        )

    def assign_to(self, server):
        """Assign this task to a server and reserve resources."""
        if self.can_run_on(server):
            server.available_cpu -= self.cpu
            server.available_memory -= self.memory
            self.assigned_server = server.name
            self.is_assigned = True
            return True
        return False

    def __repr__(self):
        return f"TaskAgent({self.name}, P{self.priority})"