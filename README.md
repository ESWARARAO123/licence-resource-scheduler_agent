?? Resource-Constrained Scheduling with Cooperative AI Agents

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![OR-Tools](https://img.shields.io/badge/OR--Tools-9.0%2B-orange)](https://developers.google.com/optimization)
[![Ollama](https://img.shields.io/badge/Ollama-LLM-green)](https://ollama.com)

A **multi-agent system** that solves resource-constrained scheduling problems (like RCPSP) using **cooperative AI agents** and explains results via **Ollama LLM**. Each task and server is an autonomous agent that negotiates resources while respecting CPU, memory, and license constraints.

> ? **Key Innovation**: No central scheduleragents self-coordinate to produce feasible schedules!

---

## ?? Features

- **? One block = One execution** (no duplicates)
- **? Priority-aware scheduling** (lower number = higher priority)
- **? Real resource constraints** (CPU cores, memory GB)
- **? License limits** (max concurrent tasks)
- **? Natural language explanations** via Ollama LLM
- **? Modular agent architecture** (easy to extend)

---

## ?? Project Structure

```bash
rcpsp-marl-ollama/
+-- data/
¦   +-- instance_count.csv        # Task definitions
¦   +-- server_data.csv           # Server specs
+-- agents/
¦   +-- task_agent.py             # Task agents (one per block)
¦   +-- resource_agent.py         # Server agents (one per server)
+-- marl_simulator.py             # Cooperative scheduling logic
+-- ollama_interface.py           # LLM explanations
+-- scheduler_or_tools.py         # Data loading utilities
+-- main.py                 
?? Installation
1. Clone the repository
https://github.com/ESWARARAO123/licence-resource-scheduler_agent.git
cd rcpsp-marl-ollama
2. Set up Python environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
pip install ortools requests
. Install Ollama (for LLM explanations)
# Linux
curl -fsSL https://ollama.com/install.sh | sh

# macOS (Homebrew)
brew install ollama

# Windows: Download from https://ollama.com/download
4. Pull an LLM model
ollama pull llama3    # Recommended
profile
Qwen3-Max
7:13 pm
?? Resource-Constrained Scheduling with Cooperative AI Agents
Python

OR-Tools

Ollama

A multi-agent system that solves resource-constrained scheduling problems (like RCPSP) using cooperative AI agents and explains results via Ollama LLM. Each task and server is an autonomous agent that negotiates resources while respecting CPU, memory, and license constraints.

? Key Innovation: No central scheduleragents self-coordinate to produce feasible schedules! 

?? Features
? One block = One execution (no duplicates)
? Priority-aware scheduling (lower number = higher priority)
? Real resource constraints (CPU cores, memory GB)
? License limits (max concurrent tasks)
? Natural language explanations via Ollama LLM
? Modular agent architecture (easy to extend)
?? Project Structure
bash


1
2
3
4
5
6
7
8
9
10
11
12
rcpsp-marl-ollama/
+-- data/
¦   +-- instance_count.csv        # Task definitions
¦   +-- server_data.csv           # Server specs
+-- agents/
¦   +-- __init__.py               # Required for Python package
¦   +-- task_agent.py             # Task agents (one per block)
¦   +-- resource_agent.py         # Server agents (one per server)
+-- marl_simulator.py             # Cooperative scheduling logic
+-- ollama_interface.py           # LLM explanations
+-- scheduler_or_tools.py         # Data loading utilities
+-- main.py                       # Main runner
?? Installation
1. Clone the repository
bash


1
2
git clone https://github.com/your-username/rcpsp-marl-ollama.git
cd rcpsp-marl-ollama
2. Set up Python environment
bash


1
2
3
4
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
pip install ortools requests
3. Install Ollama (for LLM explanations)
bash


1
2
3
4
5
6
7
# Linux
curl -fsSL https://ollama.com/install.sh | sh

# macOS (Homebrew)
brew install ollama

# Windows: Download from https://ollama.com/download
4. Pull an LLM model
bash


1
2
ollama pull llama3    # Recommended
# ollama pull mistral # Alternative
?? Input Data Format
data/instance_count.csv
dnr
2
8
1
enc0
16
16
2

Priority: Lower number = higher importance (1 = most critical) 

data/server_data.csv
aidev01
36
35%
server3
56
7.6%

Memory Calculation: 

aidev01: 100 GB total ? 65 GB available
server3: 200 GB total ? 184 GB available
?? Usage
1. Start Ollama (in a separate terminal)
bash


1
ollama serve
2. Run the scheduler
bash


1
python main.py <num_licenses>
Example:

bash


1
python main.py 3  # Allow 3 concurrent tasks
3. Sample Output


1
2
3
4
5
6
7
8
9
10
11
12
? ASSIGNED TASKS:
  - dnr (Priority 1) on aidev01
  - enc0 (Priority 2) on server3
  - enc1 (Priority 3) on server3

? PENDING TASKS:
  - es030 (Priority 4)
  - pin (Priority 5)
  - ...

?? OLLAMA EXPLANATION:
"The highest-priority blocks were scheduled first given resource constraints..."
?? How Agents Work
Task Agents (Blocks)
Represent individual tasks (dnr, enc0, etc.)
Know their resource needs (CPU, memory)
Self-check server availability
Claim resources only if feasible
Resource Agents (Servers)
Represent physical servers (aidev01, server3)
Track real-time available resources
Enforce hard limits (no over-allocation)
Cooperation Flow
Tasks sort by priority (1 ? 10)
Each task asks servers: "Can you run me?"
First available server says "Yes!" ? task claims resources
License counter ensures = N concurrent tasks
Ollama explains the final schedule
?? Ready to Optimize?
python main.py 3

