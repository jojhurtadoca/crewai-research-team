import mcp.server.fastmcp as fastmcp
import arxiv

mcp = fastmcp.FastMCP("ResearchTools")

@mcp.tool()
def search_arxiv(query: str) -> str:
    """Search real Arxiv papers."""
    client = arxiv.Client()
    search = arxiv.Search(
        query=query,
        max_results=3,
        sort_by=arxiv.SortCriterion.Relevance
    )
    
    results = []
    for result in client.results(search):
        results.append(f"Title: {result.title}\nSummary: {result.summary[:300]}...\nURL: {result.pdf_url}\n")
    
    if not results:
        return f"No Arxiv results found for: {query}"
    return "\n---\n".join(results)

@mcp.tool()
def generate_summary(text: str) -> str:
    """Mock summarizer for long papers."""
    return f"Summary of {len(text)} chars: Main points are A, B, and C."

@mcp.tool()
def fetch_web_trends(topic: str) -> str:
    """Mock tool to fetch current web trends."""
    return f"Trending now on {topic}: Significant focus on Agentic Workflows and Vector Database optimizations."

@mcp.tool()
def verify_claims(claims: list[str]) -> str:
    """Mock tool to verify research claims."""
    return f"Verification: {len(claims)} claims checked. 95% confidence in sources."

if __name__ == "__main__":
    mcp.run()
