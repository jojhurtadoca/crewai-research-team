import asyncio
from core.mcp_server import fetch_web_trends, search_arxiv, verify_claims, generate_summary

def test_mcp_tools():
    print("--- Testing MCP Tools Directly ---\n")
    
    # Test fetch_web_trends
    print(f"Testing fetch_web_trends('AI Agents'):")
    print(fetch_web_trends("AI Agents"))
    print("-" * 30)
    
    # Test search_arxiv (Real search now)
    print(f"Testing search_arxiv('Model Context Protocol'):")
    print(search_arxiv("Model Context Protocol"))
    print("-" * 30)
    
    # Test verify_claims
    print(f"Testing verify_claims(['AI can code', 'RAG is useful']):")
    print(verify_claims(["AI can code", "RAG is useful"]))
    print("-" * 30)
    
    # Test generate_summary
    print(f"Testing generate_summary('Long text...'):")
    print(generate_summary("This is a very long text about something very important."))
    print("-" * 30)

if __name__ == "__main__":
    test_mcp_tools()
