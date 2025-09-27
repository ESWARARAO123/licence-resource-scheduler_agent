# agents/resource_agent.py
class ResourceAgent:
    def __init__(self, server_data):
        self.name = server_data['name']
        self.total_cpu = server_data['cpu_cores']
        self.total_memory = server_data['memory']
        self.available_cpu = self.total_cpu
        self.available_memory = self.total_memory

    def reset(self):
        """Reset available resources (for simulation)."""
        self.available_cpu = self.total_cpu
        self.available_memory = self.total_memory

    def __repr__(self):
        return f"ResourceAgent({self.name}, CPU: {self.available_cpu}/{self.total_cpu}, Mem: {self.available_memory}/{self.total_memory})"