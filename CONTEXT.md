# Project Context: Docu-Brain (Private RAG Platform)

## 1. Project Overview
**Name:** Docu-Brain
**Goal:** Build a secure, self-hosted, and scalable Retrieval-Augmented Generation (RAG) platform. The system allows users to upload private PDF documents and ask questions about them using a local Large Language Model (LLM).
**Key Differentiator:** Privacy-first. No data is sent to external APIs (like OpenAI). All inference happens locally using Ollama and self-hosted vector databases.
**Current Stage:** Phase 1 (Local Dockerized Proof of Concept).
**Future Roadmap:** AWS Deployment (EKS), Terraform Infrastructure as Code, and GitOps via ArgoCD.

## 2. Technical Stack (Phase 1)
* **Language:** Python 3.11
* **Backend Framework:** FastAPI (Async)
* **Orchestration:** Docker Compose
* **LLM Engine:** Ollama (running locally in a container)
* **Models:**
    * *Chat:* `llama3`
    * *Embeddings:* `nomic-embed-text`
* **Vector Database:** Qdrant (running locally in a container)
* **AI Orchestration:** LangChain (Community & Ollama libs)
* **PDF Processing:** `pypdf`, `langchain_text_splitters`

## 3. Architecture & Data Flow
1.  **Ingestion Pipeline (`POST /upload-doc`):**
    * User uploads a PDF file.
    * System saves the file temporarily.
    * `PyPDFLoader` extracts text.
    * `RecursiveCharacterTextSplitter` chunks text (Chunk Size: 1000, Overlap: 200).
    * `OllamaEmbeddings` converts chunks into vectors.
    * Vectors are stored in the **Qdrant** database.

2.  **Retrieval & Generation Pipeline (`POST /chat`):**
    * User sends a text query.
    * System generates an embedding for the query.
    * **Qdrant** performs a similarity search to find the top 3 relevant document chunks.
    * **LangChain** constructs a prompt containing the question + the retrieved chunks.
    * **Ollama (Llama3)** generates a response based *only* on the retrieved context.
    * Response is returned to the user via JSON.

## 4. Current Directory Structure
```text
docu-brain/
├── app/
│   ├── main.py            # Core FastAPI application logic
│   ├── requirements.txt   # Python dependencies
│   └── Dockerfile         # Multi-stage build for the FastAPI service
├── data/                  # Persistent storage volumes (ignored in git)
│   ├── qdrant_storage/    # Qdrant data persistence
│   └── ollama_models/     # Cached LLM weights
├── docker-compose.yml     # Service orchestration
└── .env                   # Environment variables

```

## 5. Service Configuration Details

### Docker Compose (`docker-compose.yml`)

* **Services:**
* `qdrant`: Exposes port `6333`. Mounts volume for persistence.
* `ollama`: Exposes port `11434`. Mounts volume to cache models (prevents re-downloading on restart).
* `backend`: Builds from `./app`. Depends on `qdrant` and `ollama`. Exposes port `8000`.


* **Environment Variables:**
* `QDRANT_URL=http://qdrant:6333`
* `OLLAMA_BASE_URL=http://ollama:11434`



### Backend Logic (`app/main.py`)

* **Endpoints:**
* `POST /upload-doc`: Accepts `UploadFile`. Async file handling.
* `POST /chat`: Accepts `QueryRequest` (Pydantic model).


* **LangChain Setup:**
* Uses `RetrievalQA` chain with `chain_type="stuff"` (injects all context into one prompt).
* Retriever searches for `k=3` nearest neighbors.



### Dependencies (`requirements.txt`)

* `fastapi`, `uvicorn`, `python-multipart`
* `langchain-community`, `langchain-ollama`
* `qdrant-client`
* `pypdf`, `tiktoken`

## 6. Implementation Constraints & Rules

* **Code Style:** Pythonic, async/await where possible.
* **Error Handling:** Use `HTTPException` for API errors.
* **Performance:** Avoid loading the embedding model globally if it blocks startup; strictly follow the `get_vector_store` dependency injection pattern used in `main.py`.
* **Networking:** All services communicate via the internal Docker network using service names (e.g., `http://ollama:11434`, not localhost).

## 7. Immediate Tasks (For Context)

We are currently ensuring the local environment works reliably.

* Need to verify that the `ollama` container has pulled the required models (`llama3`, `nomic-embed-text`) before the API attempts to call them.
* Ensuring persistence of Qdrant data across container restarts.

## 💡 How to use this with Copilot
1.  **Copy the text above.**
2.  If you are using **VS Code**, create a new file named `CONTEXT.md` in your root folder and paste this content there. Leave it open while you work. Copilot often reads open tabs to understand context.
3.  If you are using **Copilot Chat**, start your session by pasting this: *"Here is the full context for my project, Docu-Brain. Please review this architecture and stack before answering my next questions: [PASTE CONTENT HERE]"*
