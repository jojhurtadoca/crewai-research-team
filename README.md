# Tech Research Crew (FastAPI)

A multi-agent system powered by CrewAI using a **Hierarchical Architecture** to research and write about technology trends.

*Project created in February 2026.*

## Architecture & Patterns
- **Hierarchical Crew**: Agents are organized with a manager-worker structure for complex task decomposition.
- **Role-Based Research**: Specialized agents for "Researcher" and "Writer" roles.
- **FastAPI Wrapper**: Asynchronous API endpoints to trigger and monitor agent progress.

## Tech Stack
- **FastAPI**: Modern web API service.
- **CrewAI**: Task-oriented multi-agent framework.
- **Hugging Face**: LLM provider (Mistral-8x7B via Inference API).
- **DeepEval**: AI testing tool for evaluating agent outputs.
- **RAG for Research**: Enhanced with a vector engine (FAISS) to ground research in local documents.
- **MCP Server**: Implements the Model Context Protocol to bridge the agents with external research tools (e.g., Arxiv).

## How to Use
1. **Start the API**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
2. **Execute Research**:
   Access the interactive docs at `http://127.0.0.1:8000/docs` and use the `/research` endpoint.
   **cURL Example**:
   ```bash
   curl -X POST "http://127.0.0.1:8000/research" -H "Content-Type: application/json" -d '{"topic": "Quantum Computing breakthroughs in 2024"}'
   ```
3. **The Result**: The **Researcher** agent will gather data, and the **Writer** agent will compile a structured technical report.

## Testing RAG & MCP
- **RAG (Vector Engine)**:
  - Place tech papers in `data/research/`.
  - Send: `{"topic": "Summarize the specific findings in our local paper about X"}`.
- **MCP (Research Tools)**:
  - The agent will automatically use `search_arxiv` if it needs more academic data.
  - Test by asking: `"Research the latest AI trends and include Arxiv summaries."`

## To-Do
- [ ] **Fact-Checking**: Add a `Fact-Checker` agent to verify claims in the research.
- [ ] **Search Tool**: Implement a tool for the Research Agent to search the web (e.g., DuckDuckGo Search).
- [ ] **Persistence**: Export the final result to a `.md` file automatically.
- [ ] **Model Selection**: Allow switching between Groq and Hugging Face via API parameters.

## Setup
1. **Configure Environment**: Create a `.env` file with `HUGGINGFACE_API_KEY` and `DJANGO_SECRET_KEY`.
   - **Hugging Face Token Setup**:
     - Go to [Hugging Face Settings > Tokens](https://huggingface.co/settings/tokens).
     - Create a **Fine-grained Token** (recommended) or a classic token.
     - **Required Permissions**: Under the **Inference** scope, ensure **"Make calls to Inference Providers"** and **"Make calls to your Inference Endpoints"** are checked.
     - Copy the token and add it to your `.env`: `HUGGINGFACE_API_KEY=hf_...`
   - **Secret Key**: Generate a secure `DJANGO_SECRET_KEY` for the application.
2. **Virtual Environment**:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run Tests (Optional)**:
   ```bash
   pytest tests_deepeval.py
   ```
