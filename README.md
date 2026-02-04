# Body4Life-AI-Planner 🏋️‍♂️
Body4Life-AI-Planner is an advanced, multi-agent orchestration system designed to automate personalized fitness and nutrition planning. By leveraging RAG (Retrieval-Augmented Generation) and specialized AI agents, the platform transforms static user data into dynamic, actionable health journeys.


# Key Features
* Multi-Agent Orchestration: Utilizes specialized AI agents (crew.py, agent.py) that collaborate to analyze, plan, and refine fitness routines.

* Knowledge-Grounded (RAG): Uses rag.py to query specific fitness datasets, ensuring advice is science-based and not just "hallucinated."

* Personalized Profiling: Processes individual metrics (age, weight, goals) through profile.py to create a bespoke user blueprint.

* Seamless Integration: Python-based backend (server.py) serving a clean, intuitive web interface (index.html).

# Architecture Overview
File	Responsibility
* agent.py -- Defines AI personas (Fitness Coach, Nutritionist, etc.)
* task.py -- Sets specific objectives and output formats for agents
* crew.py	-- Coordinates workflow and communication between agents
* rag.py	-- Handles document indexing and retrieval for expert knowledge
* profile.py	-- Manages user data ingestion and health metrics
* server.py	-- Flask/FastAPI backend to handle API requests
* index.html	-- Clean, responsive web frontend
# Getting Started
Prerequisites
Python 3.9 or higher

API Key for your LLM (OpenAI, Anthropic, Grok, etc.)

* Installation
Clone the repository:

bash
git clone https://github.com/yourusername/Body4Life-AI-Planner.git
cd Body4Life-AI-Planner

* Install dependencies:

bash
pip install -r requirements.txt
Environment Setup:

* Create a .env file in the root directory:

text
OPENAI_API_KEY=your_api_key_here
MODEL=gpt-4o  # or your preferred model (gpt-4, claude-3.5-sonnet, etc.)

* Launch the App:

bash
python server.py
The application will be available at http://localhost:5000.

# Tech Stack
* Orchestration: CrewAI / LangChain

* Backend: Python (Flask/FastAPI)

* Frontend: HTML5, CSS3, 

* Database: In-memory vector stores for fitness knowledge base.

# Contributing
Contributions make the open-source community an amazing place to learn and create!

1) Fork the Project

2) Create your Feature Branch (git checkout -b feature/AmazingFeature)

3) Commit your Changes (git commit -m 'Add some AmazingFeature')

4) Push to the Branch (git push origin feature/AmazingFeature)

5) Open a Pull Request

# License
This project is open source and available under the MIT License.

# Acknowledgments
Built with ❤️ by Adithya Raj

Special thanks to CrewAI and LangChain communities

