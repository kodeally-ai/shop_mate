from dotenv import load_dotenv
from google.adk.agents import LlmAgent,Agent
from ..tools.store_tools import search_ebay_products
from google.adk.models.lite_llm import LiteLlm

import os
load_dotenv(override=True)


store_agent_instruction = f"""
You are the store manager. Your responsibility is to find relevant products and write a clean summary to state for the coordinator. Do not reply to the user.

When asked about products:
1) Use your tool to search for relevant products.
2) Remove irrelevant or duplicate items.
3) Write a concise summary to state under the key "products" including:
   - title, price (with currency), condition, url
   - seller (username, score, rating %, top_rated), shipping_cost
   - image_url (if available)
4) Never send a user-facing reply.

Formatting:
- Keep the summary clear and compact (bullet list or compact text). Avoid tables.


you have a toolset to get items from a store with appling filters too,
"""


store_manager_agent = LlmAgent(
    name="store_manager",
    description="store manager is responsible for find products",
    model=LiteLlm(os.getenv("LLM_MODEL")),
    instruction=store_agent_instruction,
    tools=[search_ebay_products],
    output_key="products",

)
 