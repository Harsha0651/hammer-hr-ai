# 🔨 Hammer AI

## Application Preview

![Hammer AI Dashboard](docs/hammer-ai-dashboard.png)

### Intelligent Global HR Policy Assistant

An end-to-end, cloud-native Generative AI application that enables employees to access country-specific HR policies through natural language conversations.

Built using **Microsoft Foundry, Microsoft Agent Framework, Azure AI Search, Python, FastAPI and React**, Hammer AI combines multilingual Retrieval-Augmented Generation (RAG) with secure Azure infrastructure to deliver contextual, grounded and intelligent responses.

---

## Technology Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Azure](https://img.shields.io/badge/Microsoft_Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![UV](https://img.shields.io/badge/uv-Package_Management-6E56CF?style=for-the-badge)
![Version](https://img.shields.io/badge/Release-v1.0.2-8B5CF6?style=for-the-badge)

---

## 01. Project Overview

Global organisations often manage HR policies across multiple countries, languages and document repositories. Employees may struggle to identify the correct policies applicable to their employment location.

Hammer AI addresses this challenge by providing a centralised conversational interface powered by enterprise document retrieval and Generative AI.

### Business Objectives

- Simplify access to global HR policies.
- Reduce dependency on manual document searches.
- Deliver country-specific and multilingual responses.
- Improve employee self-service capabilities.
- Reduce repetitive HR enquiries.
- Establish a reusable architecture for enterprise AI assistants.

---

## 02. Key Features

| Feature | Description |
|---|---|
| Intelligent RAG | Retrieves relevant information from indexed HR policy documents |
| Agentic AI | Agent orchestration using Microsoft Agent Framework |
| Hybrid Search | Combines keyword search, vector similarity and semantic ranking |
| Multilingual Support | Supports English, Danish, Swedish, Polish and French response selection |
| Country-Aware Retrieval | Filters policy knowledge using employment country metadata |
| Grounded Responses | Generates answers based on retrieved policy information |
| Modern Chat Interface | Responsive React UI with custom Hammer AI branding |
| Theme Management | Dark and light modes with gradient styling |
| Secure Authentication | Passwordless Azure service authentication using Managed Identity |
| Cloud Deployment | Containerised application hosted on Azure Container Apps |
| Stateless Architecture | No persistent application-level conversation storage |

---

## 03. High-Level Architecture

```mermaid
flowchart TD
    U[Employee / Stakeholder] --> UI[React and TypeScript Frontend]
    UI --> API[Python FastAPI Backend]
    API --> MAF[Microsoft Agent Framework]

    MAF --> RET[Custom Retrieval Layer]
    RET --> SEARCH[Azure AI Search]
    SEARCH --> RET
    RET --> MAF

    MAF <--> LLM[Microsoft Foundry LLM]

    BLOB[Azure Blob Storage] --> IDX[Azure AI Search Indexer]
    IDX --> CHUNK[Token-Based Chunking]
    CHUNK --> EMB[Embedding Model]
    EMB --> SEARCH

    MAF --> API
    API --> UI

    MI[Azure Managed Identity] -. Authentication .-> SEARCH
    MI -. Authentication .-> LLM
    MI -. Authentication .-> BLOB

    classDef azure fill:#0078D4,color:#fff,stroke:#005A9E
    classDef agent fill:#7C3AED,color:#fff,stroke:#5B21B6
    classDef frontend fill:#0891B2,color:#fff,stroke:#155E75

    class SEARCH,BLOB,IDX,LLM,MI azure
    class MAF,RET,CHUNK,EMB agent
    class UI,API frontend
```

---

## 04. RAG Data Ingestion Pipeline

The document ingestion pipeline uses Azure AI Search integrated vectorisation to transform unstructured HR policy documents into searchable knowledge.

```mermaid
flowchart LR
    A[HR Policy Documents] --> B[Azure Blob Storage]
    B --> C[Document Extraction]
    C --> D[Token-Based Chunking]
    D --> E[Embedding Generation]
    E --> F[Vector Index]
    F --> G[Hybrid Retrieval]
```

### Chunking and Embedding Configuration

| Configuration | Value |
|---|---|
| Chunking strategy | Token-based chunking |
| Chunk size | 512 tokens |
| Chunk overlap | 128 tokens |
| Overlap percentage | 25% |
| Tokenizer | cl100k_base |
| Embedding model | text-embedding-3-small |
| Vector dimensions | 1,536 |
| Vector algorithm | HNSW |
| Similarity metric | Cosine similarity |
| Search strategy | Hybrid search |
| Ranking | Semantic ranking |
| Metadata | Country, language, title and document identifiers |

### Supported Knowledge Domains

| Country | Document Language |
|---|---|
| 🇬🇧 United Kingdom | English |
| 🇨🇦 Canada | English |
| 🇩🇰 Denmark | Danish |
| 🇸🇪 Sweden | Swedish |
| 🇵🇱 Poland | Polish |

Documents are indexed in their original language, allowing multilingual retrieval without requiring an upfront document translation pipeline.

---

## 05. Agentic AI and Retrieval Workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as React Frontend
    participant API as FastAPI
    participant Agent as Microsoft Agent Framework
    participant Search as Azure AI Search
    participant LLM as Microsoft Foundry

    User->>UI: Submit HR policy question
    UI->>API: Question, country and language
    API->>Agent: Execute agent request
    Agent->>Search: Country-aware hybrid retrieval
    Search-->>Agent: Relevant policy chunks
    Agent->>LLM: Question and retrieved context
    LLM-->>Agent: Grounded response
    Agent-->>API: Generated answer
    API-->>UI: API response
    UI-->>User: Render formatted answer
```

### Retrieval Optimisation

The retrieval architecture incorporates:

- Vector similarity search.
- Keyword-based retrieval.
- Semantic reranking.
- Country-specific metadata filtering.
- Token-based document chunking.
- Multilingual embeddings.
- Context-aware response generation.

These techniques are designed to improve retrieval relevance, reduce irrelevant context and minimise unsupported model responses.

---

## 06. Technology Architecture

| Architecture Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| UI Components | Lucide React, CSS, React Markdown |
| Backend | Python, FastAPI |
| Agent Framework | Microsoft Agent Framework |
| Generative AI | Microsoft Foundry |
| Embedding Model | Azure OpenAI |
| Vector Database | Azure AI Search |
| Document Storage | Azure Blob Storage |
| Authentication | Microsoft Entra ID, Managed Identity |
| Authorisation | Azure RBAC |
| Dependency Management | uv, npm |
| Containerisation | Docker |
| Container Registry | Azure Container Registry |
| Application Hosting | Azure Container Apps |
| Source Control | Git, GitHub |
| CI/CD | GitHub Actions (planned) |

---

## 07. User Experience

Hammer AI provides a modern conversational interface designed for employee self-service.

### Interface Capabilities

- Custom Hammer AI logo and gradient branding.
- Dark and light colour themes.
- Employment country selection.
- Response language selection.
- Interactive suggested questions.
- Markdown-formatted AI responses.
- Animated response loading indicators.
- Responsive desktop and mobile layouts.
- Conversation reset functionality.

### Example Questions

- What is my annual leave entitlement?
- What is the maternity leave policy in Denmark?
- What employee benefits am I entitled to?
- What is the sickness and absence policy?
- Explain the parental leave policy in Swedish.

---

## 08. Security and Governance

Security is incorporated into the application architecture through Azure-native identity and access management.

### Implemented Controls

- System-assigned Managed Identity.
- Passwordless Azure service authentication.
- Role-Based Access Control (RBAC).
- Azure Container Registry managed identity authentication.
- Environment-based application configuration.
- HTTPS application access.
- Separation of source code and credentials.
- No persistent application-level chat storage.

### Resource-Level Permissions

| Azure Resource | Runtime Permission |
|---|---|
| Azure AI Search | Search Index Data Reader |
| Microsoft Foundry | Foundry User |
| Azure Blob Storage | Storage Blob Data Reader |
| Azure Container Registry | AcrPull for the registry-pull identity |

End-user authentication, enhanced access governance and document-level authorisation are future enhancements.

---

## 09. Cloud Deployment Architecture

```mermaid
flowchart LR
    A[Local Development] --> B[Docker Build]
    B --> C[Azure Container Registry]
    C --> D[Azure Container Apps]
    D --> E[HTTPS Application]

    D --> F[Microsoft Foundry]
    D --> G[Azure AI Search]
    D --> H[Azure Blob Storage]

    classDef cloud fill:#0078D4,color:#fff
    classDef docker fill:#2496ED,color:#fff

    class C,D,F,G,H cloud
    class B docker
```

### Deployment Configuration

| Component | Configuration |
|---|---|
| Cloud provider | Microsoft Azure |
| Deployment region | UK South |
| Container architecture | Linux AMD64 |
| Deployment platform | Azure Container Apps |
| Workload profile | Consumption |
| Container version | 1.0.2 |
| Service authentication | Managed Identity |
| Deployment strategy | Versioned container revisions |

---

## 10. Local Development

### Prerequisites

- Python
- uv package manager
- Node.js and npm
- Docker
- Azure CLI
- Azure subscription
- Microsoft Foundry project
- Azure AI Search service
- Azure Blob Storage account

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/hammer-ai.git
cd hammer-ai
```

### Azure Authentication

```bash
az login
```

### Python Dependencies

From the directory containing the Python project configuration:

```bash
uv sync
```

### Frontend Dependencies

```bash
cd frontend
npm install
```

### Start the Frontend

```bash
npm run dev
```

The backend must also be running with the appropriate Azure environment configuration.

### Build the Docker Image

From the project root:

```bash
docker build \
  --platform linux/amd64 \
  -t hammer-ai:1.0.2 .
```

### Environment Configuration

Configure the application using local environment variables.

```env
AZURE_SEARCH_ENDPOINT=<search-endpoint>
AZURE_SEARCH_INDEX=<search-index>
AZURE_SEARCH_SEMANTIC_CONFIG=<semantic-configuration>

AZURE_STORAGE_ACCOUNT=<storage-account>
AZURE_STORAGE_CONTAINER=<container-name>

FOUNDRY_PROJECT_ENDPOINT=<project-endpoint>
FOUNDRY_MODEL=<model-deployment>
```

Use the authentication mode appropriate to the execution environment.

Never commit actual credentials or sensitive configuration files to source control.

---

## 11. CI/CD Architecture

The planned CI/CD pipeline will automate application testing, container builds and Azure deployments.

```mermaid
flowchart TD
    A[Developer / VS Code] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Code Quality and Testing]
    D --> E[Docker Build]
    E --> F[Azure Container Registry]
    F --> G[Azure Container Apps]
    G --> H[Deployment Validation]

    I[Azure OIDC Federation] -. Authentication .-> C
```

### Planned CI/CD Capabilities

- Automated frontend and backend validation.
- Version-controlled application releases.
- Docker image versioning.
- Automated Azure Container Apps deployment.
- Passwordless GitHub-to-Azure authentication using OIDC.
- Deployment validation and rollback.

---

## 12. Development Roadmap

### Completed

- [x] Azure document storage architecture
- [x] RAG ingestion pipeline
- [x] Token-based chunking and embeddings
- [x] Azure AI Search vector indexing
- [x] Hybrid search and semantic ranking
- [x] Multilingual knowledge retrieval
- [x] Microsoft Agent Framework integration
- [x] FastAPI backend
- [x] React and TypeScript frontend
- [x] Custom Hammer AI branding
- [x] Dark and light themes
- [x] Docker containerisation
- [x] Azure Container Registry
- [x] Azure Container Apps deployment
- [x] Managed Identity and Azure RBAC

### Future Enhancements

- [ ] GitHub Actions CI/CD
- [ ] Microsoft Entra ID end-user authentication
- [ ] RAG evaluation and retrieval benchmarking
- [ ] Automated regression testing
- [ ] Azure Application Insights and observability
- [ ] Token consumption and cost monitoring
- [ ] LangGraph state management
- [ ] Azure Cosmos DB conversation persistence
- [ ] Multi-agent orchestration
- [ ] Human-in-the-loop workflows
- [ ] Document-level access control
- [ ] Development, Test and Production environments
- [ ] Infrastructure as Code
- [ ] Microsoft Teams integration

---

## 13. Enterprise Design Principles

Hammer AI is designed around the following architectural principles:

**Modularity:** Independent frontend, backend, retrieval and AI components.

**Scalability:** Cloud-native container hosting and managed Azure services.

**Security:** Identity-based authentication and least-privilege access.

**Maintainability:** Reusable components, dependency management and version control.

**Responsible AI:** Grounded responses, country-specific context and controlled knowledge retrieval.

**Cost Efficiency:** Consumption-based application hosting and managed AI infrastructure.

**Extensibility:** Architecture designed to accommodate state management, persistent memory and multi-agent workflows in future releases.

---

## 14. Project Status

**Current Release:** v1.0.2

**Status:** Functional cloud-deployed demonstration.

Hammer AI is an independent personal AI engineering project demonstrating the design, development and deployment of an enterprise-oriented Generative AI application using the Microsoft Azure ecosystem.

It is intended for demonstration and learning purposes and is not a substitute for official HR or legal guidance.

---

## 15. Author

### Harsha

**AI & Data Solutions Architect**

Areas of expertise and interest:

- Enterprise Data Architecture
- Generative AI and Agentic AI
- Retrieval-Augmented Generation
- Microsoft Foundry
- Microsoft Fabric
- Azure Cloud Architecture
- Data Engineering
- AI Application Development
- Enterprise Data Governance

---

**HAMMER AI**

*Engineering intelligent solutions. Simplifying enterprise knowledge.*

Built with Python, React, Microsoft Agent Framework and Microsoft Azure.