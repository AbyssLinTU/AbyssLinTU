<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/workflow-dark.svg">
  <img src="assets/workflow-light.svg" width="860" alt="Workflow: idea, code, AI agent with RAG, memory and tools, release">
</picture>

# Hi, I'm Heorhii Kravchenko

I'm a software engineer based in the Czech Republic. I automate business processes and integrate RAG and AI agents into applications, mostly with TypeScript and Python.

## What I'm working on

### Business process automation

[my-n8n](https://github.com/AbyssLinTU/my-n8n) is my own workflow automation platform, similar to n8n. You build a process on a visual canvas from steps: call an API, transform data with code, check a condition, send a Telegram message. Every step shows its input and output, so you can see where a process goes wrong.

The platform has user accounts, saved credentials, run history, and monitoring with Prometheus, Grafana and Loki. It's built with Next.js, Node.js, PostgreSQL and Redis, and I've also ported the backend to C# with ASP.NET Core.

### RAG and AI agents inside applications

- [Espanso Studio](https://github.com/AbyssLinTU/espanso-studio) is my open source desktop app for Espanso, a text expander. Its built-in assistant answers questions from the documentation and drafts macros, which you check in the editor before saving. It combines full-text and vector search in a local SQLite database and works with OpenAI, Gemini, Anthropic and Ollama.

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/espanso-dark.svg">
    <img src="assets/espanso-light.svg" width="860" alt="A macro built in Espanso Studio: typing :sign inserts a signature">
  </picture>

- The [C# version of my-n8n](https://github.com/AbyssLinTU/n8n-cs) has an AI step: it sends a prompt to OpenAI or Gemini in the middle of a workflow and passes the answer to the next step.
- A prototype mobile gallery in React Native finds photos by description, using Gemini embeddings and pgvector.

Right now I'm going deeper into RAG backends in Python with FastAPI, LangChain and pgvector.

## Tools I use

- Languages: TypeScript, Python, C#, Rust, SQL
- Web: React, Next.js, Node.js, FastAPI, ASP.NET Core, Tailwind CSS
- Desktop and mobile: Tauri, React Native
- Data: PostgreSQL, Redis, SQLite
- AI and automation: LangChain, pgvector, sqlite-vec, n8n, Claude Code
- Infrastructure: Docker, GitHub Actions, Grafana, Linux

## How to reach me

Message me on [LinkedIn](https://www.linkedin.com/in/heorhii-kravchenko-b6b787350/). I speak English, Czech, Ukrainian and Russian.
