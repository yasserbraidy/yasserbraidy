<div align="center">

# Hi, I'm Yasser 👋

**Senior-level Full-Stack Developer** · .NET, Clean Architecture, React & TypeScript
Based in Lebanon · Open to remote engineering roles

<hr/>

I build enterprise-grade web systems end to end: **.NET backends** designed with Clean Architecture and CQRS, and **React + TypeScript** frontends on top of them. My focus is **systems integration** (connecting internal and third-party systems reliably) and **applied AI** (putting LLM-based features into real products, not demos).

I also create tech and AI content.

[![Portfolio](https://img.shields.io/badge/Portfolio-yasserbr.dev-0b1220?style=for-the-badge&logo=googlechrome&logoColor=white)](https://yasserbr.dev)
[![GitHub](https://img.shields.io/badge/GitHub-yasserbraidy-0b1220?style=for-the-badge&logo=github&logoColor=white)](https://github.com/yasserbraidy)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Yasser%20Albraidy-0b1220?style=for-the-badge)](https://www.linkedin.com/in/yasseralbraidy/)

</div>

## Tech stack

![C#](https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white)
![.NET](https://img.shields.io/badge/.NET-512BD4?style=flat-square&logo=dotnet&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=flat-square&logo=microsoftsqlserver&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare-F38020?style=flat-square&logo=cloudflare&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

**Architecture and patterns:** Clean Architecture · CQRS · MediatR · multi-tenant SaaS · REST APIs

## Featured projects

### [mono-reactnet-starter](https://github.com/yasserbraidy/mono-reactnet-starter)
A production-minded starter where the **.NET API and the React client ship as one app** (one server in production, one command in development). It is the foundation I reuse for new products, so it is built around the things every real system ends up needing.

- **Backend:** .NET with Clean Architecture, CQRS and MediatR, a `Result` pattern instead of exceptions across layers, and a pipeline of behaviors (validation, feature gating, enforcement rules).
- **Identity and security:** JWT with refresh-token rotation, multi-channel MFA with recovery codes, permission-based RBAC, multi-tenant workspaces with per-member feature switches.
- **Integration surface:** signed outbound webhooks with retries and SSRF protection, per-workspace API keys, Hangfire background jobs, SignalR notifications.
- **Quality:** integration tests against a real PostgreSQL (Testcontainers).

**Stack:** .NET · React · TypeScript · PostgreSQL · SignalR · Hangfire · Docker

### [Scraper](https://github.com/yasserbraidy/Scraper)
A **distributed web scraper with cited question answering on top**: scalable stateless workers crawl job sites described in a config file, a page is versioned only when its real content changes, and a second phase lets you ask questions about the crawled data with **RAG and GraphRAG**, every answer carrying citations.

- **Crawling:** per-site RabbitMQ queues with retry and dead-letter handling; Redis holds the shared "seen" set, a per-domain rate limiter (a site gets its configured requests per second however many workers run) and a robots cache; PostgreSQL stores the results; Clean Architecture and CQRS on .NET. Respects `robots.txt` and per-site politeness limits.
- **RAG and GraphRAG:** structure-aware chunking, embeddings in pgvector, hybrid keyword + vector retrieval, and a knowledge graph in PostgreSQL (2,109 nodes and 4,161 edges in my run, each edge backed by a quoted span from its source page). Answers carry numbered citations, and the system refuses when the sources do not contain the answer. Model calls run as queued jobs with the same retry and dead-letter handling, cached by content hash, with every call's cost recorded.
- **Measured, not claimed:** a benchmark and a write-up of where the speedup stops (8 workers gave 4.26x in my run, and the report explains why it flattens), plus a 30-question evaluation of RAG against GraphRAG. In my run plain RAG answered more correctly overall (16 of 26 answerable questions against 11), GraphRAG led only on multi-hop retrieval, and the report traces why instead of hiding it. The gold answers are checked against stored text, not by a human, and the report says so.
- **Operations:** one `docker compose up`, `--scale worker=N`, an autoscaler script, and documented failure scenarios and known limitations.

**Stack:** .NET · RabbitMQ · Redis · PostgreSQL + pgvector · OpenAI models · React · TypeScript · Docker

## My contribution skyline

<div align="center">

![Yasser's contribution skyline](./profile-3d-contrib/theme-neon-cyan.svg)

</div>

![Weekly contribution activity](./profile-3d-contrib/activity-graph.svg)

> The taller the building, the busier the day. The skyline is generated automatically every day from my GitHub activity.
