from crewai import Agent, Task, Crew, Process
from crewai.tools import tool
from core.llm import llm, groq_llm
from core.mcp_server import search_arxiv, fetch_web_trends, verify_claims
from core.rag import research_rag

# Initialize RAG for Research Team
research_rag.index_research([
    "Model Context Protocol (MCP) is an open standard that enables developers to build secure, two-way connections between their data sources and AI-powered tools.",
    "RAG (Retrieval-Augmented Generation) is a technique for enhancing the accuracy and reliability of generative AI models with facts fetched from external sources.",
    "AI Agents are autonomous entities that can use tools to perform complex multi-step tasks.",
    "CrewAI is a platform for orchestrating role-playing, collaborative AI agents.",
    "AutoGPT-style agents often struggle with long-term memory without a vector store."
])

# Wrap MCP tools for CrewAI
@tool("Search_Arxiv")
def search_arxiv_tool(query: str):
    """Search academic papers on Arxiv"""
    return search_arxiv(query)

@tool("Fetch_Web_Trends")
def fetch_web_trends_tool(topic: str):
    """Fetch current web trends on a topic"""
    return fetch_web_trends(topic)

@tool("Verify_Claims")
def verify_claims_tool(claims: list[str]):
    """Verify specific research claims"""
    return verify_claims(claims)

mcp_tools = [search_arxiv_tool, fetch_web_trends_tool, verify_claims_tool]

def get_crew(topic: str):
    manager = Agent(
        role='Chief Research Coordinator',
        goal='Analyze the input topic to decide if it needs external research (MCP/Arxiv) or just creative writing. Delegate tasks to the most appropriate agent.',
        backstory='You are an expert at understanding user intent. You decide whether a query needs technical data, web trends, or just an LLM-based creative response. You oversee the whole process to ensure the final output is high-quality and factual.',
        llm=groq_llm, # Using Groq for smarter management
        allow_delegation=True
    )

    researcher = Agent(
        role='Researcher',
        goal=f'Perform technical deep-dives into {topic}. Use MCP tools only when real data is needed.',
        backstory='Data-driven scientist. You use "Search_Arxiv" for academic papers and "Fetch_Web_Trends" for news. If the topic is too broad or non-technical, you rely on your training but prioritize tools for accuracy. Always provide links.',
        llm=llm,
        tools=mcp_tools,
        verbose=True,
        max_iter=5,
        allow_delegation=True
    )

    writer = Agent(
        role='Content Strategist',
        goal=f'Create a high-quality response based on the research. If no research was possible, use your internal knowledge to provide a helpful answer.',
        backstory='Expert writer. You take raw data or general topics and turn them into structured, professional responses.',
        llm=llm,
        verbose=True,
        allow_delegation=True
    )

    task1 = Task(
        description=f"Analyze '{topic}'. If it's a technical trend, use MCP tools (Arxiv/Web). If it's a general question, synthesize a high-quality answer. Gather all necessary facts and URLs.",
        agent=researcher,
        expected_output="A list of key findings, technical insights, and verified URLs if applicable."
    )
    
    task2 = Task(
        description=f"Produce the final response for the user about '{topic}'. Use the findings from the researcher. Format as Markdown. Ensure the response is complete and doesn't refer to external missing parts.",
        agent=writer,
        expected_output="A complete, well-formatted Markdown response resolving the user's query."
    )

    return Crew(
        agents=[researcher, writer],
        tasks=[task1, task2],
        process=Process.hierarchical,
        manager_agent=manager
    )
