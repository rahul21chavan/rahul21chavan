# Rahul Chavan | Data Scientist · GenAI & AI Engineering

I build data and AI systems that can be measured, not just demoed: agentic Text-to-SQL, retrieval-augmented generation (RAG), LLM-as-a-judge evaluation and forecasting, alongside data engineering work that moves legacy SAS and ETL to the cloud.

📍 Mumbai, India · 🌐 [Portfolio](https://rahul21chavan.github.io) · 🤗 [Hugging Face](https://huggingface.co/rahul21chavan) · 📄 [Resume](https://github.com/rahul21chavan/RAHUL_CHAVAN_RESUME) · 🏅 [Certifications](https://github.com/rahul21chavan/Certifications)

![Profile views](https://komarev.com/ghpvc/?username=rahul21chavan&color=blue)

![Agentic AI](https://img.shields.io/badge/Agentic_AI-6E40C9?logo=probot&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?logo=langgraph&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonwebservices&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?logo=microsoftazure&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-412991?logo=openai&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-0A7E8C)

## ⭐ Flagship projects

Each one runs end to end on free tiers, has tests in CI, and comes with a live demo or a reproducible paper.

| Project | What it does | Try it |
|---|---|---|
| **[Chat with Your Data (MCP app)](https://github.com/rahul21chavan/chat-with-your-data-mcp)** | Ask an AI assistant such as Claude about a database in plain English and get an interactive chart inside the chat. A Model Context Protocol server with an MCP Apps chart view: the assistant writes the SQL, and the server checks it, runs it read-only with time and size limits, and draws the result. Works with your own CSV or SQLite files, and the server needs no AI key. Released as v1.0.0. | [Live demo](https://chat-with-your-data-mcp.vercel.app) |
| **[LLM Judge Eval](https://github.com/rahul21chavan/llm-as-judge-agentic-ai)** | Production-grade LLM-as-a-judge evaluation for RAG and Text-to-SQL. Pick any LLM as the judge, score each model 0 to 1 on faithfulness, answer relevancy, context precision and recall, correctness and SQL equivalence, rank models by RMSE or by head-to-head Elo, and get a production recommendation backed by quality gates and a bootstrap significance test. Web app, API server, CLI and Docker image. | [Live demo](https://llm-as-judge-agentic-ai.vercel.app) |
| **[Voice to SQL](https://github.com/rahul21chavan/voice-to-sql)** | Ask a database out loud. Whisper (Groq), Gemini audio or the browser's speech engine transcribes the question, a deterministic clean-up fixes numbers and names, then intent, SQL generator and validator agents write safe read-only SQL that runs on SQLite in the browser, and the answer is read back to you. Released as v1.0.0 with a Docker image. | [Live demo](https://voice-to-sql.vercel.app) |
| **[Agentic Text2SQL](https://github.com/rahul21chavan/agentic-text2sql)** | Five cooperating agents (intent, SQL generation, validation with self-repair, execution, summary) plus an LLM judge that grades free LLMs against 28 ground-truth questions and ranks them by RMSE. | [Live demo](https://agentic-text2sql.vercel.app) |
| **[Zero-Cost RAG](https://github.com/rahul21chavan/zero-cost-rag)** | A full RAG pipeline with no paid services: in-browser parsing and chunking, MiniLM embeddings in a Web Worker, hybrid BM25 + vector search fused with Reciprocal Rank Fusion, and answers with clickable citations. Works with no API key. | [Live demo](https://zero-cost-rag.vercel.app) |
| **[Multi-Horizon Forecasting Benchmark](https://github.com/rahul21chavan/multi-horizon-forecasting-benchmark)** | Reproducible study of when machine learning beats statistical baselines 1 to 15 days ahead, on three public data sets. Rolling-origin backtests, Diebold–Mariano tests, and online conformal intervals that lift 80% interval coverage from 54–73% to 81–88%. Written up as a paper. | [Paper](https://github.com/rahul21chavan/multi-horizon-forecasting-benchmark/blob/main/paper/paper.pdf) |

## Areas of focus

- **Agentic AI:** multi-agent pipelines with intent checks, validators, self-repair and refusal of unsafe requests
- **MCP:** Model Context Protocol servers and apps that give AI assistants safe data access and interactive charts
- **LLM evaluation:** LLM-as-a-judge metrics, ground-truth benchmarks, RMSE and Elo model ranking
- **RAG:** chunking, embeddings, hybrid retrieval and grounded, cited answers
- **Data engineering:** Python, SQL, PySpark, Databricks, Snowflake, ETL and cloud data platforms
- **Code migration:** SAS to PySpark and SAS to Snowflake conversion tooling

## Technical toolkit

**Languages:** Python · TypeScript · SQL

**AI engineering:** LLMs · RAG · AI agents · Model Context Protocol (MCP) · LLM-as-a-judge · LangChain · Gemini · Groq · Whisper · Transformers.js · Ollama · Azure AI Foundry

**Machine learning:** LightGBM · scikit-learn · time-series forecasting · conformal prediction

**Data & cloud:** PySpark · Databricks · Snowflake · SQLite · AWS · Azure

**Application development:** React · Vite · Streamlit · REST APIs · Docker · Vercel · GitHub Actions

## More projects

### GenAI and AI applications
- [databricks-azure-ai-foundry](https://github.com/rahul21chavan/databricks-azure-ai-foundry): template integrating Databricks Jobs with Azure AI Foundry agents and thread-based conversations.
- [deepseek-pdf-assistant](https://github.com/rahul21chavan/deepseek-pdf-assistant): local PDF question answering with chunking, a vector store and an Ollama model.
- [SmartQuery-AI](https://github.com/rahul21chavan/SmartQuery-AI): natural-language-to-SQL generator using Gemini and other LLM APIs.
- [MediBot-AI-Health-Assistant](https://github.com/rahul21chavan/MediBot-AI-Health-Assistant): hospital FAQ chatbot prototype with a Gemini fallback.
- [ai-data-visualization-agent](https://github.com/rahul21chavan/ai-data-visualization-agent): LLM-written analysis code run in an E2B sandbox to chart a CSV.
- [generative-ai-apps](https://github.com/rahul21chavan/generative-ai-apps): Streamlit experiments, including an ATS resume matcher.

### Data engineering and SAS modernization
- [sas-to-pyspark-agent](https://github.com/rahul21chavan/sas-to-pyspark-agent): SAS-to-PySpark translator combining rule-based parsing with Gemini (tested in CI).
- [sas-lineage-extractor](https://github.com/rahul21chavan/sas-lineage-extractor): SAS data lineage extractor with Graphviz diagrams and Excel/PDF export (tested in CI).
- [sas-code-extractor](https://github.com/rahul21chavan/sas-code-extractor): splits SAS programs into PROC, DATA-step and macro blocks as JSON.
- [sascode](https://github.com/rahul21chavan/sascode): React + TypeScript SAS-to-Snowflake SQL converter.
- [PySparkScriptGen](https://github.com/rahul21chavan/PySparkScriptGen): Gemini-assisted SAS-to-PySpark script conversion.
- [data-engineering-projects](https://github.com/rahul21chavan/data-engineering-projects): PySpark ETL pipeline and LLM document analysis notebooks.
- 📝 Case study: [Migrating SAS to PySpark with three small tools](https://rahul21chavan.github.io/case-studies/sas-to-pyspark.html)
- [data-ai-migration-whitepapers](https://github.com/rahul21chavan/data-ai-migration-whitepapers) and [Agentic-Framework-Docs](https://github.com/rahul21chavan/Agentic-Framework-Docs): whitepapers on SQL/ETL modernization and agent-based SAS-to-Snowflake migration.

### Learning notes
[python-pyspark-learning](https://github.com/rahul21chavan/python-pyspark-learning) · [langchain-gemini-notebooks](https://github.com/rahul21chavan/langchain-gemini-notebooks) · [neo4j-notes](https://github.com/rahul21chavan/neo4j-notes) · [data-engineering-interview-questions](https://github.com/rahul21chavan/data-engineering-interview-questions) · [agentic-rag-whitepaper](https://github.com/rahul21chavan/agentic-rag-whitepaper)

## How I build

- Measure it: ground-truth sets, tests in CI and statistical checks instead of demo-only claims.
- Keep it safe: validate generated SQL and code before it runs, and refuse unsafe requests.
- Keep it free to try: free tiers, in-browser execution and bring-your-own-key, with no secrets in source control.
- Document scope and limitations clearly.

## Connect

- Portfolio: [rahul21chavan.github.io](https://rahul21chavan.github.io)
- GitHub: [@rahul21chavan](https://github.com/rahul21chavan)
- Hugging Face: [@rahul21chavan](https://huggingface.co/rahul21chavan)
