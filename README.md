# Multi-Agent Customer Support Automation with CrewAI

This project refactors a Jupyter notebook implementation of a multi-agent customer support system into a modular Python project. It uses [CrewAI](https://crewai.com) to orchestrate agents that handle customer inquiries and perform quality assurance.

## Project Structure

- `main.py`: Entry point for the application.
- `src/`: Core logic package.
  - `agents.py`: Agent definitions and configurations.
  - `tasks.py`: Task definitions.
  - `tools.py`: Tool configurations (e.g., website scraping).
  - `crew.py`: Crew assembly and orchestration.
  - `utils.py`: Utility functions (e.g., API key loading).
- `requirements.txt`: Python dependencies.
- `.env.example`: Template for environment variables.

## Getting Started

1. **Clone the repository**:
   ```bash
   git clone git@github.com:WajahatAliBasharat073/Multi-Agent-Customer-Support-Automation-with-CrewAI.git
   cd Multi-Agent-Customer-Support-Automation-with-CrewAI
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and add your `OPENAI_API_KEY`.
   ```bash
   cp .env.example .env
   ```

4. **Run the application**:
   ```bash
   python main.py
   ```
