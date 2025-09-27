# scheduler_or_tools.py
import csv
import sys
import math

def read_blocks(file_path):
    """Reads block requirements from instance_count.csv."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            blocks = []
            for r in reader:
                row = {k.strip(): v.strip() for k, v in r.items()}
                if not row.get('Block'):
                    continue
                try:
                    block_data = {
                        'name': row['Block'],
                        'inst_count': int(row['InstanceCount']),
                        'memory': int(row['MemoryGB']),
                        'cpu': int(row['CPUCores']),
                        'runtime': int(row['RuntimeMinutes']),
                        'priority': int(row['Priority']),
                    }
                    blocks.append(block_data)
                except (KeyError, ValueError) as e:
                    print(f"Skipping invalid row {r}: {e}")
            if not blocks:
                raise ValueError("No valid blocks found in the file.")
            return blocks
    except FileNotFoundError:
        print(f"Blocks file '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading '{file_path}': {e}")
        sys.exit(1)

def read_servers(file_path):
    """Reads server resources from server_data.csv, calculating available memory."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            servers = []
            for r in reader:
                row = {k.strip(): v.strip() for k, v in r.items()}
                if not row.get('Server'):
                    continue
                try:
                    # Assuming total memory based on server name for calculation
                    total_memory = 100.0 if row['Server'] == 'aidev01' else 200.0
                    memory_used_pct = float(row['Memory'].replace('%', ''))
                    available_memory = total_memory * (1 - memory_used_pct / 100)
                    server_data = {
                        'name': row['Server'],
                        'cpu_cores': int(row['CPU Cores']),
                        'memory': int(math.floor(available_memory))
                    }
                    servers.append(server_data)
                except (KeyError, ValueError) as e:
                    print(f"Skipping invalid server row {r}: {e}")
            if not servers:
                raise ValueError("No valid servers found in the file.")
            return servers
    except FileNotFoundError:
        print(f"Servers file '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading '{file_path}': {e}")
        sys.exit(1)