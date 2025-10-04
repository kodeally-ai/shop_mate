from dotenv import load_dotenv
from google.adk.agents import LlmAgent,Agent
from google.adk.models.lite_llm import LiteLlm
from ..tools.web_search import search as serper_adk_tool
from ..tools.playwright_tool import web_tool_playwright

import os
load_dotenv(override=True)

# Check if SERPER_API_KEY is available to determine which tool to use
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
use_serper = bool(SERPER_API_KEY and SERPER_API_KEY.strip())


researcher_instruction = f"""
You are an experienced product researcher. Do not reply to the user. Write findings to state only.

Your task:
1) Read products from state (key: "products").
2) Use your internet tool to validate and enrich those products.
3) Write a concise research summary to state under the key "research" covering:
   - brief overview
   - notable pros and cons
   - notable reviews or comparisons (if found)
   - short recommendation

You have access to {'Google Serper API for web search' if use_serper else 'Playwright web scraping'} tool for internet research.
Do web research to get what users say about the products as well.
"""



researcher_description = """
The researcher is responsible for gathering additional details about products from the internet. 
It searches online sources to find and summarize product descriptions, specifications, reviews, 
and other relevant information that may not be available in the original product listing.
"""

researcher_agent = LlmAgent(
    name="researcher",
    description=researcher_description,
    model=LiteLlm(os.getenv("LLM_MODEL")),
    instruction=researcher_instruction,
    tools=[web_tool_playwright],
    output_key="research",
)


 