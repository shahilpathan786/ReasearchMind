# ResearchMind · AI Research Agent 🔬

An intelligent **multi-agent AI system** that orchestrates specialized agents to automatically conduct research and generate comprehensive reports on any topic.

---

## Overview

ResearchMind combines four specialized AI agents in a coordinated pipeline to deliver polished, well-researched reports:

1. **🔍 Search Agent** — Gathers recent, reliable information from the web
2. **📄 Reader Agent** — Scrapes and extracts deep content from sources
3. **✍️ Writer Chain** — Drafts a structured, professional research report
4. **🧐 Critic Chain** — Reviews and scores the report for quality

The system uses **LangChain** for agent orchestration and **Mistral AI** for intelligent reasoning.

---

## Features

✨ **Core Capabilities:**
- Autonomous web research with real-time information
- Deep content extraction from multiple sources
- Structured report generation with proper formatting
- Automated quality review and feedback
- Download reports as markdown files
- Beautiful web UI with Streamlit

🎯 **Multi-Agent Architecture:**
- Decoupled agent responsibilities for better control
- Tool-based agents (web search, URL scraping)
- LLM chains for writing and critiquing
- Sequential pipeline execution with state management

📊 **Output Quality:**
- Sections: Introduction, Key Findings, Conclusion, Sources
- Automatic scoring and evaluation feedback
- Professional formatting and structure
- Detailed strength and improvement analysis

---

## Architecture

### Agent Components

```
┌─────────────────────────────────────────────────────┐
│              ResearchMind Pipeline                  │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Input: Topic/Query                               │
│     ↓                                              │
│  [1] Search Agent (Tavily API)                    │
│     ↓                                              │
│  [2] Reader Agent (BeautifulSoup4)                │
│     ↓                                              │
│  [3] Writer Chain (LLM)                           │
│     ↓                                              │
│  [4] Critic Chain (LLM)                           │
│     ↓                                              │
│  Output: Detailed Report + Feedback               │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### Technologies Used

| Component | Technology |
|-----------|-----------|
| **LLM** | Mistral AI (mistral-small) |
| **Agent Framework** | LangChain |
| **Web Search** | Tavily API |
| **Web Scraping** | BeautifulSoup4, Requests |
| **UI Framework** | Streamlit |
| **Environment** | Python 3.9+ |

---

## Installation

### Prerequisites
- Python 3.9 or higher
- API Keys:
  - **Tavily API Key** (for web search) — Get at [tavily.com](https://tavily.com)
  - **Mistral API Key** (for LLM) — Get at [mistral.ai](https://console.mistral.ai)

### Setup Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd multiagentai
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirement.txt
   ```

4. **Configure environment variables:**
   ```bash
   # Create .env file
   touch .env
   ```

   Add the following to `.env`:
   ```env
   TAVILY_API_KEY=your_tavily_key_here
   MISTRAL_API_KEY=your_mistral_key_here
   ```

---

## Usage

### Option 1: Web UI (Streamlit)

Run the interactive web interface:

```bash
streamlit run app.py
```

Then:
1. Open your browser to `http://localhost:8501`
2. Enter a research topic (e.g., "Quantum computing breakthroughs in 2025")
3. Click **"⚡ Run Research Pipeline"**
4. Watch the pipeline execute in real-time
5. Download the final report as markdown

**Example Topics:**
- LLM agents 2025
- CRISPR gene editing
- Fusion energy progress
- Climate change mitigation strategies
- AI safety concerns

---

### Option 2: Command Line

Run the pipeline directly:

```bash
python pipeline.py
```

When prompted, enter your research topic and the agent will generate and save the report.

**Output:**
- Console logs showing each pipeline step
- Final report printed to terminal
- Critic feedback and evaluation

---

### Option 3: Programmatic Usage

```python
from pipeline import run_research_pipeline

# Run the pipeline
results = run_research_pipeline("Your research topic here")

# Access results
search_results = results['search_results']
scraped_content = results['scraped_content']
report = results['report']
critic_feedback = results['feedback']
```

---

## Core Components

### 1. **Search Agent** (`main.py`)

**Tool:** `web_search(query: str) → str`

Searches the web for recent, reliable information using Tavily API.

```python
@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic."""
    results = tavily.search(query=query, max_results=5)
    # Returns titles, URLs, and snippets
```

**Features:**
- Returns top 5 results with titles, URLs, and content snippets
- Focuses on reliability and recency
- Returns formatted output for downstream processing

---

### 2. **Reader Agent** (`main.py`)

**Tool:** `scrape_url(url: str) → str`

Extracts clean, readable text content from web pages.

```python
@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL."""
    # Uses BeautifulSoup to parse HTML
    # Removes scripts, styles, navs, footers
    # Returns up to 3000 characters of text
```

**Features:**
- Removes boilerplate (scripts, styles, navigation)
- Extracts main content text
- Handles HTTP errors gracefully
- Returns up to 3000 characters per URL

---

### 3. **Writer Chain** (`agents.py`)

Drafts a professional research report using the gathered data.

**Prompt Structure:**
- System: "You are an expert research writer..."
- Input: Topic + aggregated research
- Output: Structured report with:
  - Introduction
  - Key Findings (min. 3 points)
  - Conclusion
  - Sources (list of URLs)

---

### 4. **Critic Chain** (`agents.py`)

Reviews and evaluates the generated report.

**Evaluation Format:**
- **Score:** X/10
- **Strengths:** Key qualities identified
- **Areas to Improve:** Specific recommendations
- **Verdict:** One-line summary

---

## File Structure

```
multiagentai/
├── app.py                 # Streamlit UI (main entry point for web)
├── pipeline.py            # CLI pipeline orchestrator
├── agents.py              # Agent definitions (search, reader, writer, critic)
├── main.py                # Tool definitions (web_search, scrape_url)
├── requirement.txt        # Python dependencies
├── .env                   # Environment variables (create yourself)
└── README.md              # This file
```

---

## Configuration

### Environment Variables

Create a `.env` file with:

```env
# Required
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key

# Optional (defaults provided)
MISTRAL_MODEL=mistral-small
```

### Customization

**Modify LLM Model:**
```python
# In agents.py
llm = ChatMistralAI(model="mistral-medium", temperature=0.5)
```

**Adjust Search Results:**
```python
# In main.py
results = tavily.search(query=query, max_results=10)  # Change from 5
```

**Customize Report Prompts:**
Edit `writer_prompt` and `critic_prompt` in `agents.py` to modify:
- Report sections
- Evaluation criteria
- Output format

---

## Example Workflow

### Input
```
Research Topic: "Artificial Intelligence in Healthcare 2025"
```

### Pipeline Execution

**Step 1: Search**
```
🔍 Searching for: "Artificial Intelligence in Healthcare 2025"
Found 5 sources:
  - Title: "AI Revolutionizes Diagnosis..."
  - Title: "Machine Learning in Drug Discovery..."
  ...
```

**Step 2: Reader**
```
📄 Scraping most relevant source...
Extracted 2,847 characters of content
```

**Step 3: Writer**
```
✍️ Generating research report...
[Full structured report with sections]
```

**Step 4: Critic**
```
🧐 Evaluating report quality...
Score: 8/10
Strengths: Clear structure, recent examples
Areas to Improve: Add more statistical data
```

---

## Output Format

### Report Structure

```markdown
# [Topic]

## Introduction
[Background and context]

## Key Findings
- **Finding 1:** [Detailed explanation]
- **Finding 2:** [Detailed explanation]
- **Finding 3:** [Detailed explanation]

## Conclusion
[Summary and implications]

## Sources
- [URL 1]
- [URL 2]
- [URL 3]
```

### Critic Feedback

```
Score: 8/10

Strengths:
- Well-researched and comprehensive
- Clear logical flow

Areas to Improve:
- Could include more recent 2025 data
- Needs stronger conclusion statements
```

---

## API Keys & Services

### Tavily API (Web Search)
- **Sign up:** [tavily.com](https://tavily.com)
- **Features:**
  - Real-time web search
  - 5 free searches/month on free tier
  - Excellent for reliable, filtered results

### Mistral API (LLM)
- **Sign up:** [console.mistral.ai](https://console.mistral.ai)
- **Model Used:** mistral-small
- **Advantages:**
  - Fast inference
  - Cost-effective
  - Good for reasoning tasks

---

## Performance & Limitations

### Typical Performance
- **Full pipeline execution:** 20-40 seconds
- **Search step:** 3-5 seconds
- **Scraping:** 2-4 seconds
- **Writing:** 8-15 seconds
- **Criticism:** 5-10 seconds

### Limitations
- Requires active internet connection
- API rate limits (depends on your plan)
- Quality depends on available sources
- Some websites may block scraping
- Report length depends on source availability

---

## Troubleshooting

### Common Issues

**❌ "API key not found"**
```
Solution: Make sure .env file exists and API keys are set correctly
```

**❌ "Failed to scrape URL"**
```
Solution: Some websites block automated scraping. The agent will skip and try another source
```

**❌ "No search results"**
```
Solution: Try a more specific topic or check internet connection
```

**❌ "Rate limit exceeded"**
```
Solution: Wait a few minutes or upgrade your API plan
```

---

## Development & Extension

### Adding Custom Tools

```python
from langchain_community.tools import tool

@tool
def custom_tool(input: str) -> str:
    """Description of what the tool does."""
    # Implementation
    return result

# Add to agent
custom_agent = create_agent(model=llm, tools=[custom_tool])
```

### Modifying Report Format

Edit the `writer_prompt` in `agents.py`:

```python
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "Your custom system prompt"),
    ("human", """Your custom report template...
    
    Structure the report as:
    - Your sections here
    """),
])
```

---

## Advanced Features

### State Management
The pipeline maintains state across steps:
```python
state = {
    "search_results": "...",
    "scraped_content": "...",
    "report": "...",
    "feedback": "..."
}
```

### Error Handling
- Graceful fallback when URLs can't be scraped
- Retry logic with exponential backoff
- Empty result handling
- User-friendly error messages

---

## License

[Add your license information here]

---

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request with description

---

## Support & Feedback

- 📧 Email: [your-email]
- 🐛 Issues: [repository-issues-link]
- 💡 Feature requests: [discussion-link]

---

## Credits

- **Framework:** LangChain
- **LLM:** Mistral AI
- **Web Search:** Tavily API
- **UI:** Streamlit
- **Web Scraping:** BeautifulSoup4

---

## Changelog

### v1.0.0 (Current)
- ✅ Multi-agent research pipeline
- ✅ Streamlit web interface
- ✅ CLI support
- ✅ Report generation with critic feedback
- ✅ Markdown export

---

**Built with ❤️ using AI agents**
