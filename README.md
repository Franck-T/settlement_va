# 🧠 Settlement_VA — Agentic AI Settlement Assistant  
### CrewAI • Multi-Agent System • Custom Tools • Knowledge Base • Python Packaging


## 📌 Overview

**Settlement_VA** is an **agentic AI system** designed to automate settlement-related tasks using a coordinated team of autonomous agents.  
It integrates:

- 🤖 **CrewAI-style agents** defined in `crew.py`  
- 🛠️ **Custom tools** for knowledge lookup and task execution  
- 📚 **Knowledge base ingestion** under `/knowledge`  
- 📝 **Task orchestration engine** (`src/settlement_va/main.py`)  
- 🧪 **Test suite** validating tool and agent behaviors  
- 📦 **Pyproject-based packaging** (`pyproject.toml`)  
- 🔐 Environment-driven configuration (`.env`)  



## 🎯 Problem / Goal

Settlement procedures (immigration settlement, onboarding assistance, resource lookup, etc.) involve:

- Searching large knowledge bases  
- Repetitive user-directed tasks  
- Responding with accurate, grounded information  
- Coordinating multi-step reasoning  
- Maintaining context across tasks  

This project aims to build an automated **Settlement Virtual Assistant (VA)** using an **agentic system** capable of:

1. Retrieving structured knowledge  
2. Executing settlement-related actions  
3. Coordinating subtasks across agents  
4. Delivering reliable, context-grounded outputs  
5. Being fully extensible with additional tools or agents  

---

## 📂 Project Structure

```
settlement_va/
│
├── src/
│ └── settlement_va/
│ ├── crew.py # Defines agents, roles, tasks, crew configuration
│ ├── main.py # Main entrypoint for running the agentic pipeline
│ ├── tools/ # Custom tools exposed to agents
│ │ ├── custom_tool.py
│ │ └── init.py
│ ├── config/ # Agent/task configuration templates
│ └── kmain.txt # Knowledge/system prompt reference
│
├── knowledge/ # Knowledge base consumed by agents
│
├── tests/ # Test suite (agent + tool validation)
│
├── task_outputs/ # Logs and generated task artifacts
│
├── pyproject.toml # Packaging + dependency management
├── uv.lock # Locked dependency versions (UV package manager)
│
├── .env # Environment variables (API keys, model settings)
├── README.md # Documentation (replaced by this improved version)
├── hello.py # Sanity check script
└── .gitignore
```

## Installation

Ensure you have Python >=3.10 <3.13 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/settlement_va/config/agents.yaml` to define your agents
- Modify `src/settlement_va/config/tasks.yaml` to define your tasks
- Modify `src/settlement_va/crew.py` to add your own logic, tools and specific args
- Modify `src/settlement_va/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the settlement_va Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.


Let's create wonders together with the power and simplicity of crewAI.
