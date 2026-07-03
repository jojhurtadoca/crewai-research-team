import os
import pytest
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric, HallucinationMetric

# Ensure you have OPENAI_API_KEY or another supported provider set
# DeepEval uses this to evaluate metrics

def test_research_quality():
    input_query = "What is RAG?"
    actual_output = "Retrieval Augmented Generation combines LLMs with external data sources like vector databases to reduce hallucinations."
    retrieval_context = [
        "RAG is a technique to improve LLM accuracy using external vector databases.",
        "It involves fetching relevant documents before generating a response."
    ]
    
    test_case = LLMTestCase(
        input=input_query,
        actual_output=actual_output,
        retrieval_context=retrieval_context
    )
    
    # 1. Relevancia: ¿La respuesta responde a la pregunta?
    relevancy_metric = AnswerRelevancyMetric(threshold=0.7)
    
    # 2. Fidelidad: ¿La respuesta se basa en el contexto recuperado?
    faithfulness_metric = FaithfulnessMetric(threshold=0.7)
    
    # 3. Alucinación: ¿Hay información inventada fuera del contexto?
    hallucination_metric = HallucinationMetric(threshold=0.7)
    
    assert_test(test_case, [relevancy_metric, faithfulness_metric, hallucination_metric])

def test_mcp_tool_usage():
    # Test case for tool reasoning
    test_case = LLMTestCase(
        input="Search for papers about agents in Arxiv",
        actual_output="I found two papers: one on AI Agents and another on RAG Optimization via the ResearchTools MCP server.",
        retrieval_context=["ResearchTools MCP server successfully returned 2 papers for the 'agents' query."]
    )
    metric = AnswerRelevancyMetric(threshold=0.8)
    assert_test(test_case, [metric])
