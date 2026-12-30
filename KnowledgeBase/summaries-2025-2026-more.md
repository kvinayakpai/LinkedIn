# More 2025 and 2026 links

Read on 30 December 2026. Summaries are in AI's own words and not yet checked by me. Where a page was long, only its opening, or its opening and closing parts, were read. [Back to index](README.md)

## Agents, MCP and agent societies

- [Agentic RAG using CrewAI](https://medium.com/@ansumandasiiit/agentic-rag-using-crewai-6a5f2d366020): A walk-through with code of retrieval where agents can use outside tools and break a hard question into smaller steps, which plain retrieval from one index cannot do. Only the opening was read.
- [To MCP or not to MCP, Part 1](https://sanjmo.medium.com/to-mcp-or-not-to-mcp-part-1-a-critical-analysis-of-anthropics-model-context-protocol-571a51cb9f05): Sanjeev Mohan and Rajesh Parikh ask whether MCP can become the common way to connect agents to tools, and set it against other integration patterns. Only the opening was read.
- [To MCP or not to MCP, Part 2](https://sanjmo.medium.com/to-mcp-or-not-to-mcp-part-2-economic-impact-of-the-mcp-standard-2bd0f8e961eb): Looks at who gains from MCP. Wide adoption needs the original application vendors to offer servers, not only AI companies and independent developers. Only the opening was read.
- [Review of the paper on AI Agents and Agentic AI, Part 1](https://innovatingecosystems.substack.com/p/part-1-review-of-paper-on-ai-agents): Amit Trivedi introduces the Sapkota paper in plain terms and argues the field is moving from single smart tools to systems that work together.
- [AI Agents vs. Agentic AI](https://arxiv.org/abs/2505.10468): A review paper that treats agents as modular, task-specific systems and agentic AI as several agents with shared memory and coordination, then maps uses and failure modes of each. Abstract only.
- [Introducing ambient agents](https://www.langchain.com/blog/introducing-ambient-agents): Harrison Chase describes agents that watch streams of events and ask the person only when needed, through notify, question and review steps. An email assistant is the first example.
- [LangChain and LangGraph are dead?](https://medium.com/@writertripathi/langchain-and-LangGraph-are-dead-so-what-to-use-4a6033621fce): Recounts why LangChain appeared, says it has grown much more complicated, and goes through seven other frameworks with reasons to use or avoid them.
- [Everything about Moltbook](https://tech.yahoo.com/social-media/articles/everything-know-moltbook-reddit-openclaw-124629374.html): A TechRadar account of the social network for AI agents: it went viral, had a serious security breach and was bought by Meta, and the alarming posts were far less autonomous than they looked. Only the first part was read.
- [Moltbook's "lethal trifecta"](https://tech.yahoo.com/cybersecurity/articles/moltbook-viral-social-media-ai-111836957.html): A Fortune piece in which security researchers warn of exposed data, malicious add-ons and prompt injection, and treat the site as a warning about an internet of agents. Only the first part was read.
- [Project Sid](https://arxiv.org/abs/2411.00114): Simulations of 10 to over 1,000 agents in Minecraft, where they took on roles, followed and changed rules and passed on culture. The authors call the results preliminary. Abstract only.

## Models, research and learning

- [Large Concept Models](https://medium.com/@ansumandasiiit/understanding-large-concept-models-lcms-the-next-step-in-ais-evolution-c2a754f0fec4): Explains models that work on whole concepts or sentences rather than tokens, with hoped-for gains in coherence and work across languages.
- [REFORMS reporting standards](https://arxiv.org/abs/2308.07832): Nineteen researchers offer a 32-question checklist to prevent common validity and reproducibility failures in science that uses machine learning. Abstract only.
- [AI for Everyone](https://www.deeplearning.ai/courses/ai-for-everyone/): Andrew Ng's non-technical course on what AI can and cannot do, running AI projects and effects on society.
- [Generative AI for Everyone](https://www.deeplearning.ai/courses/generative-ai-for-everyone/): Andrew Ng's beginner course on how generative AI works, prompting, and its effect on business and society.
- [The Batch, issue 253](https://www.deeplearning.ai/the-batch/issue-253/): Andrew Ng suggests treating "agentic" as a matter of degree, so there is no need to argue whether a system is truly an agent. Only his letter was read.

## Jobs, code and cost

- [McKinsey's AI agents](https://www.businessinsider.com/mckinsey-workforce-ai-agents-consulting-industry-bob-sternfels-2026-1): The CEO counts AI agents as part of the workforce, about 25,000 of them beside 40,000 people, and the firm is looking for candidates who can also think like engineers. Only the first part was read.
- [Uber on the cost of AI](https://www.businessinsider.com/uber-coo-andrew-macdonald-ai-token-spending-harder-justify-2026-5): Uber's operations chief says heavier token use has not yet shown a matching rise in useful features, which makes the spend harder to justify.
- [C++ creator on AI code](https://www.indiatoday.in/technology/news/story/c-creator-says-ai-writes-rubbish-code-senior-coders-preferring-retirement-instead-of-dealing-with-it-2914417-2026-05-20): Bjarne Stroustrup is critical of AI-written code and says some senior coders would rather retire than deal with it. Only the opening was read.
- [Agentic AI and jobs in India](https://analyticsindiamag.com/ai-news-updates/agentic-ai-to-create-3-mn-new-tech-jobs-in-india-in-5-years-says-servicenow/): ServiceNow research expects over 10 million jobs to change and about 3 million new tech jobs by 2030.
- [Why Python is no longer my first choice](https://python.plainenglish.io/why-python-is-no-longer-my-first-choice-for-data-science-5900658b2969): The writer now picks SQL, dbt, Polars and other tools according to the job and the team, while still using Python.

## Data platforms

- [Databricks Workflows and Azure Data Factory](https://medium.com/@santidey1947/how-databricks-workflows-is-proving-to-be-better-than-azure-data-factory-for-orchestration-ec328f8031df): A proof of concept aimed at cutting a 25-minute pipeline to under 10, mostly lost to start-up time, followed by a feature comparison that favours Workflows.
- [Processing semi-structured JSON](https://medium.com/@santidey1947/general-framework-to-process-semi-structured-json-files-cc1e4c67ca4e): A configuration-driven framework on Azure and Databricks that flattens JSON feeds into tables for Power BI reporting.
- [DuckDB goes distributed?](https://mehdio.substack.com/p/duckdb-goes-distributed-deepseeks): Looks at DeepSeek's smallpond, which spreads DuckDB work across machines, and says scaling up one machine is still the simpler route for most needs.
- [Databricks to acquire Neon](https://www.entrepreneur.com/en-in/news-and-trends/databricks-to-acquire-neon-in-usd-1-billion-deal-to-power/491664): A reported USD 1 billion deal for serverless Postgres. Over 80 per cent of Neon's databases were being created by agents.
- [Databricks and Mooncake](https://venturebeat.com/data-infrastructure/databricks-set-to-accelerate-agentic-ai-by-up-to-100x-with-mooncake): Databricks buys a startup that aims to make Postgres data ready for analytics without separate ETL pipelines. Only the first part was read.
- [DAX user-defined functions](https://medium.com/microsoft-power-bi/dax-user-defined-functions-a-game-changer-for-power-bi-development-fbef0cbcf16f): Power BI's preview feature for reusable functions, with the difference between value and expression parameters.

## AI in business

- [BlueVerse](https://www.ltm.com/services/blueverse): LTM's own product page for its enterprise AI ecosystem of agents, industry solutions and governance. Only the first part was read.
- [Nvidia's rise](https://www.indiatoday.in/technology/features/story/the-rise-and-rise-of-nvidia-and-how-it-became-worlds-most-important-company-2940373-2026-07-04): Opens at a 2008 Nvidia conference as an early sign of what later powered the AI boom. Only the opening was visible.
- [BOND: Trends in Artificial Intelligence, May 2025](https://www.bondcap.com/reports/tai/): A large slide report on the speed of AI adoption, spending, compute and token costs, competition and work. Only the contents page was read.

## Not summarised

These are linked in the blog but were not read in this round: three pieces from The Hindu, six from the Times of India, two from CNBC, one from the Economic Times, the Unstop talent report and Anthropic's Claude Sonnet 4.5 system card.
