# 🛒 Google ADK E-Commerce Assistant

> **A powerful AI-driven e-commerce platform that combines eBay product search with intelligent research capabilities using Google ADK framework**

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://python.org)
[![Google ADK](https://img.shields.io/badge/Google-ADK-green.svg)](https://github.com/google/adk)
[![UV](https://img.shields.io/badge/UV-Package%20Manager-orange.svg)](https://github.com/astral-sh/uv)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## ✨ Features

- 🔍 **Smart Product Search**: Advanced eBay product discovery with intelligent filtering
- 🧠 **AI-Powered Research**: Automated product validation and review analysis
- 🤖 **Multi-Agent Architecture**: Coordinated agents for comprehensive e-commerce assistance
- 🌐 **Web Integration**: Dual web research tools (Google Serper API + Playwright fallback)
- 💬 **Natural Language Interface**: Conversational product recommendations
- ⚡ **Fast & Efficient**: Built with modern Python tools and Google ADK

## 🏗️ Architecture

The system uses a **multi-agent architecture** with specialized roles:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Coordinator   │───▶│  Store Manager   │───▶│   Researcher    │
│   (Main Agent)  │    │  (Product Search)│    │ (Web Research)  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
   User Interface          eBay API Search        Web Scraping &
   & Orchestration         & Filtering           Review Analysis
```

### 🎯 Agent Responsibilities

- **🎪 Coordinator**: Orchestrates the entire workflow and provides user-facing responses
- **🏪 Store Manager**: Searches eBay for products using advanced filters
- **🔬 Researcher**: Validates products and gathers additional insights from the web

## 🚀 Quick Start

### Prerequisites

- **Python 3.13+** 
- **Node.js** (for Playwright MCP tools)
- **UV Package Manager** (recommended)

### 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd google_adk_with_mcp
   ```

2. **Install dependencies with UV**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   ```bash
   # Create a .env file in the project root
   cp .env.example .env  # if you have an example file
   ```

   Add the following variables to your `.env` file:
   ```env
   # Required: eBay API Configuration
   EBAY_APP_ID=your_ebay_app_id_here
   EBAY_ENV=PRODUCTION  # or SANDBOX for testing
   
   # Required: LLM Configuration
   LLM_MODEL=gpt-4o-mini  # or your preferred model
   OPENAI_API_KEY=your_openai_api_key_here
   
   # Optional: Google Serper for web search
   SERPER_API_KEY=your_serper_api_key_here
   ```

4. **Install Playwright (for web scraping fallback)**
   ```bash
   npx playwright install
   ```
   
   > **Note**: Playwright is used as a fallback when `SERPER_API_KEY` is not configured. For faster web research, get a free API key from [Serper.dev](https://serper.dev/) and add it to your `.env` file.

## 🎮 Usage

### 🏃‍♂️ Running the Application

#### **Method 1: Using Google ADK CLI (Recommended)**

```bash
# Start the interactive agent
adk run

# Start web interface
adk web

# Start server mode
adk api_server
```

#### **Method 2: Direct Python execution**

```bash
# Activate the UV environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run the agent
python -m google.adk.cli run
```

### 💬 Example Conversations

**🔍 Product Search:**
```
User: "Find me wireless headphones under $100"

Agent: 🎧 Here are some great wireless headphones under $100:

⭐ **Sony WH-CH720N** - $79.99
• ✅ Active noise canceling, 35hr battery
• 🏪 Seller: electronics_pro (98.5% rating)
• 🔗 [View on eBay](https://ebay.com/itm/...)

⭐ **JBL Tune 760NC** - $69.99  
• ✅ Wireless freedom, great bass
• ❌ Plastic build quality
• 🏪 Seller: audio_deals (99.1% rating)
• 🔗 [View on eBay](https://ebay.com/itm/...)

💡 **Recommendation**: The Sony WH-CH720N offers the best value with superior noise canceling and longer battery life.
```

**🔧 Advanced Filtering:**
```
User: "Find gaming laptops with RTX 4060, under $1200, from top-rated sellers only"

Agent: 🎮 Found 3 gaming laptops matching your criteria...
```

## 🛠️ Configuration

### 🔑 Environment Variables

Create a `.env` file in your project root with the following configuration:

```env
# ═══════════════════════════════════════════════════════════
# 🏪 EBAY API CONFIGURATION (Required)
# ═══════════════════════════════════════════════════════════
EBAY_APP_ID=your_ebay_application_id
EBAY_ENV=PRODUCTION  # Options: PRODUCTION, SANDBOX

# ═══════════════════════════════════════════════════════════
# 🤖 LLM CONFIGURATION (Required)
# ═══════════════════════════════════════════════════════════
# Model format: provider/model-name (for LiteLLM compatibility)
LLM_MODEL=gemini/gemini-2.0-flash

# ──────────────────────────────────────────────────────────
# API Keys (Choose based on your LLM_MODEL provider)
# ──────────────────────────────────────────────────────────

# For OpenAI models (gpt-4, gpt-4o, gpt-4o-mini, gpt-3.5-turbo)
OPENAI_API_KEY=sk-your_openai_api_key_here

# For Google models (gemini/gemini-pro, gemini/gemini-2.0-flash)
GOOGLE_API_KEY=your_google_api_key_here

# For Anthropic models (claude-3-sonnet, claude-3-haiku, claude-3-opus)
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# For Azure OpenAI models (azure/gpt-4, azure/gpt-35-turbo)
AZURE_API_KEY=your_azure_api_key_here
AZURE_API_BASE=https://your-resource.openai.azure.com/
AZURE_API_VERSION=2023-12-01-preview

# For Cohere models (cohere/command, cohere/command-light)
COHERE_API_KEY=your_cohere_api_key_here

# For Hugging Face models (huggingface/model-name)
HUGGINGFACE_API_KEY=your_huggingface_api_key_here

# ═══════════════════════════════════════════════════════════
# 🔍 WEB SEARCH CONFIGURATION (Optional)
# ═══════════════════════════════════════════════════════════
# Google Serper API for fast web search (alternative to current Playwright setup)
# Get your API key from: https://serper.dev/
SERPER_API_KEY=your_google_serper_api_key

# Note: Currently the system uses Playwright for web scraping (requires: npx playwright install)
# To use SERPER_API instead, modify app/sub_agents/validate_products_agent.py
```

### 🤖 LLM Model Configuration

This project uses **LiteLLM** for unified access to multiple AI providers. The model format follows the pattern: `provider/model-name`

#### 📋 Supported Model Examples:

| Provider | Model Format | Example |
|----------|-------------|---------|
| **Google Gemini** | `gemini/model-name` | `gemini/gemini-2.0-flash` |
| **OpenAI** | `model-name` | `gpt-4o-mini`, `gpt-4` |
| **Anthropic** | `model-name` | `claude-3-sonnet`, `claude-3-haiku` |
| **Azure OpenAI** | `azure/model-name` | `azure/gpt-4`, `azure/gpt-35-turbo` |
| **Cohere** | `cohere/model-name` | `cohere/command`, `cohere/command-light` |

#### 🔑 Required API Keys by Provider:

- **Google Gemini**: `GOOGLE_API_KEY` (Get from [Google AI Studio](https://makersuite.google.com/app/apikey))
- **OpenAI**: `OPENAI_API_KEY` (Get from [OpenAI Platform](https://platform.openai.com/api-keys))
- **Anthropic**: `ANTHROPIC_API_KEY` (Get from [Anthropic Console](https://console.anthropic.com/))
- **Azure**: `AZURE_API_KEY`, `AZURE_API_BASE`, `AZURE_API_VERSION`

### 🎛️ Advanced eBay Filters

The system supports comprehensive eBay filtering options:

```python
# Example filter configurations
filters = {
    "MinPrice": "50",           # Minimum price in USD
    "MaxPrice": "200",          # Maximum price in USD  
    "Condition": "New",         # New, Used, Refurbished
    "FreeShippingOnly": "true", # Free shipping filter
    "TopRatedSellerOnly": "true", # Top-rated sellers only
    "LocatedIn": "US",          # Country code
    "ListingType": "FixedPrice", # FixedPrice, Auction
    "FeedbackScoreMin": "100"   # Minimum seller feedback
}
```

## 🎯 ADK Commands Reference

### 🚀 Core Commands

| Command | Description | Use Case |
|---------|-------------|----------|
| `adk run` | **Interactive CLI mode** | Development, testing, direct chat |
| `adk web` | **Web interface** | User-friendly GUI, demos |
| `adk api_server` | **API server mode** | Production deployments, integrations, `/docs` endpoint |

### 📋 Detailed Command Usage

#### 🖥️ Interactive Mode
```bash
adk run
# Starts an interactive chat session in your terminal
# Perfect for development and testing
```

#### 🌐 Web Interface  
```bash
adk web
# Launches a web-based chat interface
# Accessible at http://localhost:8000 (default)
# Great for demos and user-friendly interactions
```

#### 🔌 API Server Mode
```bash
adk api_server
# Starts an HTTP API server
# Default URL: http://localhost:8000
# Enables integration with other applications
# RESTful endpoints for programmatic access

# Access API documentation at:
# http://localhost:8000/docs
```

### ⚙️ Command Options

```bash
# Custom port for web interface
adk web --port 3000

# Server with custom host and port
adk api_server --host 0.0.0.0 --port 8080

# Debug mode
adk run --debug

# Specify config file
adk run --config custom_config.yaml
```

### 🌐 API Server Endpoints

When running `adk api_server`, the following endpoints are available:

| Endpoint | Description | Method |
|----------|-------------|--------|
| `/docs` | **Interactive API Documentation** | GET |
| `/redoc` | **Alternative API Documentation** | GET |
| `/openapi.json` | **OpenAPI Schema** | GET |

#### 📖 Accessing API Documentation

```bash
# Start the API server
adk api_server

# Open your browser and visit:
# http://localhost:8000/docs    - Swagger UI documentation
# http://localhost:8000/redoc   - ReDoc documentation
```

#### 🔌 Example API Usage

```bash
# Check available endpoints
curl http://localhost:8000/docs

# View API schema
curl http://localhost:8000/openapi.json
```

## 🔧 Development

### 📁 Project Structure

```
google_adk_with_mcp/
├── 📂 app/
│   ├── 🤖 agent.py              # Main coordinator agent
│   ├── 📂 sub_agents/
│   │   ├── 🏪 store_agent.py    # eBay product search
│   │   └── 🔬 validate_products_agent.py  # Web research
│   └── 📂 tools/
│       ├── 🛒 store_tools.py    # eBay API integration
│       ├── 🌐 web_search.py     # Google Serper search
│       └── 🎭 playwright_tool.py # Web scraping via MCP
├── 📋 pyproject.toml            # Project dependencies
├── 🔒 uv.lock                   # Dependency lock file
├── 🚫 .gitignore               # Git ignore rules
└── 📖 README.md                # This file
```

### 🧪 Testing

```bash
# Test the application
adk run

# Test eBay API connection (activate environment first)
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python -c "from app.tools.store_tools import search_ebay_products; print(search_ebay_products('test', max_results=1))"

# Test web search functionality
# Test Playwright tool (currently active)
python -c "from app.tools.playwright_tool import web_tool_playwright; print('✅ Playwright tool loaded')"

# Test SERPER_API tool (alternative option)
python -c "from app.tools.web_search import search; print('✅ SERPER_API tool available')"

# Check if SERPER_API_KEY is configured
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('🔑 SERPER_API_KEY configured' if os.getenv('SERPER_API_KEY') else '⚠️ SERPER_API_KEY not configured (using Playwright)')"
```

### 🐛 Debugging

Enable debug logging by setting environment variables:

```bash
export ADK_DEBUG=true
export PYTHONPATH=$PYTHONPATH:$(pwd)
adk run --debug
```

## 📚 API Reference

### 🛒 eBay Search Tool

```python
from app.tools.store_tools import search_ebay_products

results = search_ebay_products(
    query="wireless mouse",
    max_results=10,
    filters={
        "MinPrice": "20",
        "MaxPrice": "50", 
        "Condition": "New",
        "FreeShippingOnly": "true"
    }
)
```

### 🔍 Web Research Tools

The system includes two internet research tools that can be used for product validation:

#### **🎭 Playwright Web Scraping (Currently Active)**
```python
from app.tools.playwright_tool import web_tool_playwright

# Uses Playwright MCP for web scraping
# Currently configured in the researcher agent
```

#### **🔍 Google Serper API (Available Alternative)**
```python
from app.tools.web_search import search

# Fast web search via Google Serper API
# Requires SERPER_API_KEY in .env file
research_data = search("product reviews wireless mouse")
```

**🔧 Tool Comparison:**

| Feature | Playwright (Current) | SERPER_API (Alternative) |
|---------|---------------------|-------------------------|
| **Setup** | `npx playwright install` | API key from [serper.dev](https://serper.dev/) |
| **Speed** | Slower (direct scraping) | Fast (API calls) |
| **Limits** | No API limits | API rate limits |
| **Cost** | Free | Free tier + paid plans |
| **Reliability** | Handles dynamic content | Structured, reliable results |
| **Usage** | Currently active in code | Available but not configured |

**🔄 Switching Tools:**

To switch from Playwright to SERPER_API:
1. Get API key from [serper.dev](https://serper.dev/)
2. Add `SERPER_API_KEY=your_key` to `.env` file  
3. Modify `app/sub_agents/validate_products_agent.py` to use `serper_adk_tool` instead of `web_tool_playwright`

## 🚨 Troubleshooting

### Common Issues

**❌ eBay API Authentication Error**
```
Solution: Verify your EBAY_APP_ID in .env file
Check: https://developer.ebay.com/my/keys
```

**❌ LLM Model Not Found**
```
Solution: Ensure your API key is correct and model is supported
Check: LLM_MODEL and corresponding API key in .env
```

**❌ Web Research Tool Issues**
```bash
# Current setup uses Playwright - reinstall if having issues
npx playwright install --force

# If you want to use SERPER_API instead:
# 1. Get a free key from: https://serper.dev/
# 2. Add SERPER_API_KEY to your .env file
# 3. Modify validate_products_agent.py to use serper_adk_tool

# Test current Playwright setup
python -c "from app.tools.playwright_tool import web_tool_playwright; print('✅ Playwright ready')"
```

**❌ UV Dependency Issues**
```bash
# Clear cache and reinstall
uv cache clean
uv sync --reinstall
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google ADK Team** - For the amazing agent development kit
- **eBay Developers** - For the comprehensive Finding API
- **Playwright Team** - For powerful web automation tools
- **UV Team** - For the fast Python package manager

---

<div align="center">

**🚀 Ready to revolutionize your e-commerce experience?**

[Get Started](#-quick-start) • [View Examples](#-example-conversations) • [API Docs](#-api-reference)

</div>
