# Docu-Brain

**Privacy-First Document Intelligence Platform**

A production-ready, self-hosted Retrieval-Augmented Generation (RAG) system for querying private documents using local Large Language Models (LLMs). Built with FastAPI, Next.js, Ollama, and Qdrant.

---

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green.svg)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Next.js-14.1-black.svg)](https://nextjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.3-blue.svg)](https://www.typescriptlang.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.sv g)](LICENSE)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [DevOps & Infrastructure](#devops--infrastructure)
- [Troubleshooting](#troubleshooting)
- [Development](#development)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Docu-Brain is an enterprise-grade document intelligence platform that enables you to upload PDF documents and ask questions about them using **completely local** AI infrastructure. No data is sent to external APIs, ensuring complete privacy and control.

### Key Advantages

- **100% Private**: All data and AI inference run on your infrastructure
- **Production-Ready**: Async FastAPI with comprehensive error handling and health checks
- **Modern Stack**: Next.js 14 with React 18 and TypeScript for type-safe frontend
- **Professional UI**: Clean, responsive interface built with Tailwind CSS
- **GPU Accelerated**: Optional NVIDIA GPU support for faster inference
- **Multi-Document Support**: Upload and query across multiple PDFs simultaneously
- **Source Tracking**: View exact document sources with page numbers for each answer
- **Health Monitoring**: Real-time system status and diagnostics
- **Fully Containerized**: One-command deployment with Docker Compose
- **Persistent Storage**: Documents and models persist across container restarts

---

## Features

### Core Functionality
- PDF document upload with drag-and-drop interface
- Intelligent text chunking with configurable parameters
- Semantic search using vector similarity (Qdrant)
- Context-aware question answering using Llama 3 8B model
- Source attribution with document references and page numbers
- Multi-document context aggregation
- Document management and clearing capabilities

### Technical Features
- Asynchronous backend using FastAPI with lifespan management
- Full TypeScript coverage in frontend for type safety
- Comprehensive error handling covering 7 failure modes
- Automated health checks validating Qdrant, Ollama, and model availability
- Automatic collection creation and model initialization
- Responsive mobile-first design
- Real-time system status monitoring
- Query performance metrics and response timing

---

## Architecture

### System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                      Frontend Layer                          │
│  ┌────────────────────────────────────────────────────┐     │
│  │   Next.js 14 + React + TypeScript + Tailwind      │     │
│  │                                                     │     │
│  │  • Document Upload Component                       │     │
│  │  • Chat Interface with Source Display             │     │
│  │  • Health Status Indicator                        │     │
│  │  • Session Statistics Dashboard                   │     │
│  └────────────────┬───────────────────────────────────┘     │
└───────────────────┼──────────────────────────────────────────┘
                    │ HTTP REST API
                    │ (axios client)
┌───────────────────▼──────────────────────────────────────────┐
│                    Backend Layer                             │
│  ┌──────────────────────────────────────────────────────┐   │
│  │            FastAPI Application                       │   │
│  │                                                       │   │
│  │  Endpoints:                                          │   │
│  │  • GET  /health          - System status            │   │
│  │  • POST /upload-doc      - PDF processing           │   │
│  │  • POST /chat            - RAG query                │   │
│  │  • DELETE /clear-documents - Reset collection       │   │
│  │                                                       │   │
│  │  Features:                                           │   │
│  │  • Lifespan context manager                         │   │
│  │  • Startup validation (Qdrant, Ollama, models)     │   │
│  │  • Auto-collection creation                         │   │
│  │  • Comprehensive error handling                     │   │
│  └────────┬─────────────────────────────┬──────────────┘   │
└───────────┼─────────────────────────────┼──────────────────┘
            │                             │
            │ LangChain Integration       │
            │                             │
    ┌───────▼────────┐           ┌────────▼────────┐
    │  Qdrant Vector │◄──────────┤  Ollama LLM     │
    │   Database     │  Vector    │   Engine        │
    │                │  Search    │                 │
    │  Storage:      │            │  Models:        │
    │  • documents   │            │  • llama3       │
    │  • 768-dim     │            │  • nomic-embed  │
    │  • COSINE      │            │                 │
    │    distance    │            │  GPU Support:   │
    └────────────────┘            │  • CUDA/ROCm    │
                                  └─────────────────┘

                    ┌──────────────────┐
                    │  Docker Compose  │
                    │                  │
                    │  • Qdrant        │
                    │  • Ollama        │
                    │  • Backend       │
                    └──────────────────┘
```

### Data Flow

**Document Upload Pipeline:**
```
PDF Upload → PyPDFLoader (text extraction) → 
RecursiveTextSplitter (chunking) → 
OllamaEmbeddings (vectorization) → 
Qdrant Storage (768-dim vectors)
```

**Query Processing Pipeline:**
```
User Question → OllamaEmbeddings (query vector) → 
Qdrant Similarity Search (top-k chunks) → 
LangChain Context Construction → 
Llama 3 LLM (answer generation) → 
Response + Source Documents
```

---

## Tech Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.11 | Core programming language |
| **FastAPI** | 0.115.0 | Async web framework |
| **LangChain** | Latest | LLM orchestration framework |
| **Qdrant Client** | 1.7.0 | Vector database client |
| **PyPDF** | Latest | PDF document parsing |
| **Ollama** | 0.15.4 | Local LLM inference engine |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| **Next.js** | 14.1.0 | React framework with SSR |
| **React** | 18.2.0 | UI component library |
| **TypeScript** | 5.3.3 | Type-safe JavaScript |
| **Tailwind CSS** | 3.4.1 | Utility-first CSS framework |
| **Axios** | 1.6.5 | HTTP client |
| **Lucide React** | 0.316.0 | Icon library |

### AI/ML Components
| Component | Model | Specifications | Purpose |
|-----------|-------|----------------|---------|
| **LLM** | Llama 3 | 8B parameters | Question answering |
| **Embeddings** | nomic-embed-text | 768 dimensions | Document vectorization |
| **Vector DB** | Qdrant | COSINE similarity | Semantic search |

### Infrastructure
- **Docker & Docker Compose**: Container orchestration
- **NVIDIA GPU**: CUDA acceleration (optional)
- **Persistent Volumes**: Data and model storage

---

##  Prerequisites

### System Requirements

**Minimum Configuration:**
- Operating System: Windows 10/11, macOS 11+, or Linux (Ubuntu 20.04+)
- CPU: 4 cores
- RAM: 8GB
- Storage: 15GB free space
- Docker Desktop or Docker Engine 20.10+

**Recommended Configuration:**
- CPU: 8+ cores
- RAM: 16GB+
- Storage: 30GB+ SSD
- GPU: NVIDIA GPU with 4GB+ VRAM (for acceleration)

### Software Dependencies

**Backend Requirements:**
- Python 3.11 or higher
- pip 23+
- Virtual environment (virtualenv or venv)

**Frontend Requirements:**
- Node.js 18 or higher
- npm 9+ or yarn

**Infrastructure Requirements:**
- Docker 24+
- Docker Compose 2.0+

**Optional:**
- NVIDIA GPU Drivers (for GPU acceleration)
- CUDA Toolkit 11.8+ (for GPU support)

---

## Installation

### Quick Start (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/yaswanthsetty/docu_brain.git
cd docu-brain

# 2. Create environment file
cp .env.example .env

# 3. Start all backend services (Qdrant, Ollama, FastAPI)
docker-compose up -d

# 4. Wait for model initialization (first run: 5-10 minutes)
# Monitor progress:
docker-compose logs -f ollama-init

# 5. Install frontend dependencies
cd frontend
npm install

# 6. Start frontend development server
npm run dev

# 7. Access the application
# Frontend: http://localhost:3000
# API Docs: http://localhost:8000/docs
# Health Check: http://localhost:8000/health
```

### Backend Only Installation

```bash
# Start Docker services
docker-compose up -d

# Verify system health
curl http://localhost:8000/health

# Use API directly via Swagger UI
# Navigate to: http://localhost:8000/docs
```

### Using PowerShell Scripts (Windows)

```powershell
# Start backend services
docker-compose up -d

# Start frontend in separate terminal
.\run_frontend.ps1

# Access at http://localhost:3000
```

---

## Usage

### Web Interface

1. **Start the Application:**
   ```bash
   # Terminal 1: Start backend services
   docker-compose up -d
   
   # Terminal 2: Start frontend
   cd frontend && npm run dev
   ```

2. **Access the Interface:**
   - Open browser to `http://localhost:3000`
   - Verify system status (indicator should be green when ready)

3. **Upload Documents:**
   - Click "Upload Documents" in the sidebar
   - Drag and drop PDF files or click to browse
   - Wait for processing (displays chunk count upon completion)
   - Uploaded documents appear in Document Library

4. **Ask Questions:**
   - Type your question in the chat input field
   - Click "Send" or press Enter
   - View AI-generated answer with source references
   - Expand "View Sources" to see document excerpts
   - Response time displayed at bottom of answer

5. **Manage Documents:**
   - Click "Clear All Documents" to remove all uploaded documents
   - Confirm deletion when prompted

### API Usage

**Upload Document:**
```bash
curl -X POST "http://localhost:8000/upload-doc" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/document.pdf"
```

**Ask Question:**
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic of this document?"}'
```

**Clear Documents:**
```bash
curl -X DELETE "http://localhost:8000/clear-documents"
```

**Health Check:**
```bash
curl http://localhost:8000/health
```

---

## API Documentation

### Available Endpoints

#### `GET /health`
System health check with detailed service status.

**Response:**
```json
{
  "status": "healthy",
  "qdrant_connected": true,
  "ollama_connected": true,
  "models_available": {
    "llama3": true,
    "nomic-embed-text": true
  }
}
```

#### `POST /upload-doc`
Upload and process PDF document for semantic search.

**Request:**
- Content-Type: `multipart/form-data`
- Parameter: `file` ( PDF file)

**Response:**
```json
{
  "status": "success",
  "filename": "document.pdf",
  "chunks_created": 42,
  "message": "Successfully processed document.pdf"
}
```

**Error Responses:**
- `400`: Invalid file format or empty file
- `500`: Processing error

#### `POST /chat`
Query documents using natural language questions.

**Request:**
```json
{
  "question": "What are the key findings in the document?"
}
```

**Response:**
```json
{
  "answer": "Based on the documents, the key findings include...",
  "source_documents": [
    {
      "source": "document.pdf",
      "page": 3,
      "content": "Relevant excerpt from the document..."
    }
  ]
}
```

**Error Responses:**
- `400`: Empty question or no documents uploaded
- `500`: LLM inference error

#### `DELETE /clear-documents`
Remove all documents from the vector database.

**Response:**
```json
{
  "status": "success",
  "message": "All documents cleared successfully"
}
```

### Interactive API Documentation

Visit **http://localhost:8000/docs** for Swagger UI with:
- Interactive "Try it out" functionality
- Complete request/response schemas
- Example payloads and responses
- Authentication configuration (if enabled)

Alternative ReDoc documentation available at **http://localhost:8000/redoc**

---

## Project Structure

```
docu-brain/
├── app/                          # FastAPI Backend Application
│   ├── main.py                  # Main application logic (435 lines)
│   ├── Dockerfile               # Backend container configuration
│   └── requirements.txt         # Python dependencies
│
├── frontend/                     # Next.js Frontend Application
│   ├── app/                     # Next.js App Router
│   │   ├── layout.tsx          # Root layout component
│   │   ├── page.tsx            # Main page (sidebar + chat interface)
│   │   └── globals.css         # Global styles
│   ├── components/              # React Components
│   │   ├── ChatInterface.tsx   # Chat UI with source display
│   │   ├── DocumentUpload.tsx  # Drag-drop upload component
│   │   ├── SourceCard.tsx      # Source document display
│   │   └── StatusIndicator.tsx # System health monitor
│   ├── lib/                     # Utility Functions
│   │   └── api.ts              # API client functions
│   ├── package.json             # Node.js dependencies
│   ├── tsconfig.json            # TypeScript configuration
│   ├── tailwind.config.js       # Tailwind CSS configuration
│   ├── next.config.js           # Next.js configuration
│   └── README.md                # Frontend documentation
│
├── k8s/                         # Kubernetes Manifests
│   ├── backend-deployment.yaml  # Backend deployment configuration
│   ├── configmap.yaml           # Configuration management
│   ├── ingress.yaml             # Ingress controller config
│   ├── namespace.yaml           # Namespace definition
│   ├── ollama-deployment.yaml   # Ollama LLM deployment
│   ├── pvc.yaml                # Persistent volume claims
│   ├── qdrant-deployment.yaml   # Qdrant vector DB deployment
│   ├── secrets.yaml             # Secrets management
│   └── README.md                # Kubernetes documentation
│
├── terraform/                   # Infrastructure as Code
│   ├── main.tf                 # Main Terraform configuration
│   ├── eks.tf                  # Amazon EKS cluster setup
│   ├── vpc.tf                  # VPC network configuration
│   ├── variables.tf            # Variable definitions
│   ├── outputs.tf              # Output values
│   ├── terraform.tfvars.example # Example variables file
│   └── README.md               # Terraform documentation
│
├── .github/                     # GitHub Actions CI/CD
│   └── workflows/
│       └── ci.yml              # Continuous integration pipeline
│
├── docs/                        # Project Documentation
│   ├── phase 1 and 2.md       # Development phases
│   └── PROJECT_STATUS.md       # Current project status
│
├── docker-compose.yml           # Service orchestration configuration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore patterns
├── build.sh                     # Docker build script (Linux/Mac)
├── build.ps1                    # Docker build script (Windows)
├── run_frontend.ps1             # Frontend launcher script
├── run_streamlit.ps1            # Streamlit UI launcher (legacy)
├── streamlit_app.py             # Streamlit UI (legacy)
├── streamlit_requirements.txt   # Streamlit dependencies
├── VERSION.txt                  # Version tracking
├── CONTEXT.md                   # Project context and architecture
└── README.md                    # This file
```

---

## Configuration

### Environment Variables

Create a `.env` file in the project root (or copy from `.env.example`):

```bash
# Qdrant Vector Database Configuration
QDRANT_URL=http://qdrant:6333
COLLECTION_NAME=documents

# Ollama LLM Configuration
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_LLM_MODEL=llama3
OLLAMA_EMBEDDING_MODEL=nomic-embed-text

# Document Processing Configuration
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

### Model Configuration

**Change LLM Model:**

Edit `app/main.py`:
```python
llm = ChatOllama(
    model="llama3",  # Options: llama3.1, mistral, codellama, etc.
    base_url=OLLAMA_BASE_URL,
    timeout=120
)
```

**Change Embedding Model:**

Edit `app/main.py`:
```python
embeddings = OllamaEmbeddings(
    model="nomic-embed-text",  # Options: mxbai-embed-large, etc.
    base_url=OLLAMA_BASE_URL
)
```

**Available Models:** Visit [Ollama Library](https://ollama.ai/library)

### Chunking Strategy

Adjust chunk parameters in `app/main.py`:
```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,        # Increase for more context per chunk
    chunk_overlap=200,      # Increase for better continuity
    length_function=len,
)
```

**Guidelines:**
- Smaller chunks (500-800): Better precision, less context
- Larger chunks (1500-2000): More context, potential noise
- Overlap: Recommended 10-20% of chunk_size for continuity

### GPU Configuration

Enable GPU acceleration in `docker-compose.yml`:
```yaml
ollama:
  deploy:
    resources:
      reservations:
        devices:
          - driver: nvidia
            count: all
            capabilities: [gpu]
```

**Verify GPU Usage:**
```bash
docker exec docu-brain-ollama nvidia-smi
```

---

## DevOps & Infrastructure

### Production Features

**Implemented Production Discipline:**
- Startup validation (Qdrant, Ollama, models)
- Lifespan context manager for proper initialization
- Comprehensive error handling (7 distinct failure modes)
- Empty collection detection and handling
- Health check endpoint with detailed status reporting
- Automatic collection creation with proper schema
- Request timeouts and retry logic

**Backend Reliability:**
```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup validation ensures system readiness"""
    # Validate Qdrant connection
    # Verify Ollama availability
    # Confirm model availability
    # Create collection if missing
    yield
    # Cleanup on shutdown
```

### Docker Configuration

**Multi-stage Builds:**
- Optimized container images
- Minimal production footprint
- Layer caching for faster builds

**Health Checks:**
- All services monitored
- Automatic restart on failure
- Startup dependencies managed

**Persistent Volumes:**
- Data survives container restarts
- Models cached for performance
- Configuration persistence

**Resource Management:**
- Memory limits defined
- CPU reservations configured
- GPU allocation (optional)

### CI/CD Pipeline

GitHub Actions workflow (`.github/workflows/ci.yml`) provides :
- Automated testing on push and pull requests
- Docker image building with caching
- Code linting (Python: Black, isort, Flake8; TypeScript: ESLint)
- Security vulnerability scanning
- Automated deployment (configurable)

### Kubernetes Deployment

Manifests in `k8s/` directory provide:
- **Deployments**: Replicated pods with health checks
- **Services**: Load balancing and service discovery
- **Ingress**: External access configuration
- **ConfigMaps**: Non-sensitive configuration
- **Secrets**: Sensitive data management
- **Persistent Volume Claims**: Stateful storage

**Deploy to Kubernetes:**
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
kubectl get pods -n docu-brain
```

### Terraform Infrastructure

IaC configuration in `terraform/` directory:
- Amazon EKS cluster provisioning
- VPC network configuration
- Security group management
- Storage provisioning
- Load balancer setup

**Deploy Infrastructure:**
```bash
cd terraform
terraform init
terraform plan
terraform apply
```

### Monitoring and Observability

**Health Monitoring:**
- `/health` endpoint for load balancers
- Docker health checks
- Kubernetes liveness and readiness probes

**Logging:**
- Structured logging to stdout
- Docker logs aggregation
- Kubernetes logging integration

**Metrics:**
- Response time tracking
- System resource monitoring
- Request rate metrics

---

## Troubleshooting

### Backend Services Not Responding

**Check Service Status:**
```bash
docker-compose ps
docker-compose logs backend
docker-compose logs qdrant
docker-compose logs ollama
```

**Common Solutions:**
```bash
# Restart all services
docker-compose restart

# Rebuild containers
docker-compose down
docker-compose up -d --build

# Check port availability
netstat -an | findstr "8000 6333 11434"  # Windows
netstat -an | grep "8000\|6333\|11434"   # Linux/Mac
```

### Models Not Found

**Pull Models Manually:**
```bash
docker exec docu-brain-ollama ollama pull llama3
docker exec docu-brain-ollama ollama pull nomic-embed-text
```

**Verify Model Installation:**
```bash
docker exec docu-brain-ollama ollama list
```

**Check Model Loading:**
```bash
docker-compose logs ollama-init
```

### Frontend Connection Issues

**Verify API URL Configuration:**
- Check `frontend/.env.local` exists
- Ensure `NEXT_PUBLIC_API_URL=http://localhost:8000`

**Test Backend Connectivity:**
```bash
# Test health endpoint
curl http://localhost:8000/health

# Verify CORS configuration
curl -i -X OPTIONS http://localhost:8000/upload-doc
```

**Check Frontend Environment:**
```bash
cd frontend
cat .env.local
npm run dev
```

### GPU Not Detected

**Verify GPU Access in Container:**
```bash
docker exec docu-brain-ollama nvidia-smi
```

**Install NVIDIA Container Toolkit (Ubuntu):**
```bash
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | \
  sudo tee /etc/apt/sources.list.d/nvidia-docker.list
sudo apt-get update && sudo apt-get install -y nvidia-container-toolkit
sudo systemctl restart docker
```

**Verify Docker GPU Support:**
```bash
docker run --rm --gpus all nvidia/cuda:11.8.0-base-ubuntu22.04 nvidia-smi
```

### Out of Memory Errors

**Reduce Resource Usage:**
- Use smaller models (7B instead of 13B/70B)
- Reduce `CHUNK_SIZE` to process less data at once
- Limit concurrent requests
- Close other applications

**Increase Docker Memory:**
- Docker Desktop → Settings → Resources → Memory
- Recommended: 16GB+ for Llama 3 8B model

**Monitor Resource Usage:**
```bash
docker stats
```

### Slow Response Times

**Expected Performance:**
- First query: 60-90 seconds (model cold start)
- Subsequent queries: 20-40 seconds (CPU inference)
- GPU-accelerated: 5-15 seconds (2-5x faster)

**Optimization Strategies:**
- Enable GPU acceleration
- Keep Ollama container running (avoid cold starts)
- Reduce `CHUNK_SIZE` for faster retrieval
- Use smaller or quantized models
- Increase system RAM

### Collection/Database Issues

**Clear and Recreate Collection:**
```bash
curl -X DELETE http://localhost:8000/clear-documents
```

**Manual Qdrant Reset:**
```bash
docker exec docu-brain-qdrant rm -rf /qdrant/storage/collections/documents
docker-compose restart backend
```

**Verify Qdrant Status:**
```bash
# Check Qdrant health
curl http://localhost:6333/health

# Access Qdrant dashboard
# Navigate to: http://localhost:6333/dashboard
```

### Document Upload Failures

**Verify File Format:**
- Only PDF files are supported
- File must not be corrupted
- File must contain extractable text (not just images)

**Check File Size:**
- Large files (>100MB) may take time
- Monitor backend logs: `docker-compose logs -f backend`

**Test with Sample Document:**
```bash
# Create a simple test PDF or use a small existing PDF
curl -X POST "http://localhost:8000/upload-doc" \
  -F "file=@test.pdf"
```

---

## Development

### Local Development (Without Docker)

**Backend Development:**
```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\Activate.ps1  # Windows

# 2. Install dependencies
cd app
pip install -r requirements.txt

# 3. Start Qdrant and Ollama containers
docker-compose up -d qdrant ollama

# 4. Run FastAPI development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Frontend Development:**
```bash
# 1. Install dependencies
cd frontend
npm install

# 2. Create environment file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# 3. Start development server
npm run dev

# 4. Access at http://localhost:3000
```

### Running Tests

**Backend Tests:**
```bash
cd app
pytest tests/ -v

# With coverage report
pytest tests/ --cov=. --cov-report=html
open htmlcov/index.html
```

**Frontend Tests:**
```bash
cd frontend
npm test

# With coverage
npm run test:coverage
```

### Code Quality

**Python Code Formatting:**
```bash
# Format code
black app/

# Sort imports
isort app/

# Lint
flake8 app/

# Type checking
mypy app/
```

**TypeScript Code Quality:**
```bash
cd frontend

# Lint
npm run lint

# Type check
npx tsc --noEmit

# Format
npx prettier --write .
```

### Docker Development

**Build Custom Image:**
```bash
# Using build script
./build.sh 1.0.0

# Manual build
docker build -t docu-brain-backend:latest -f app/Dockerfile .
```

**View Logs:**
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f ollama
docker-compose logs -f qdrant
```

**Access Container Shell:**
```bash
docker exec -it docu-brain-backend /bin/bash
docker exec -it docu-brain-ollama /bin/bash
docker exec -it docu-brain-qdrant /bin/sh
```

---

## Contributing

Contributions are welcome and appreciated. Please follow these guidelines:

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to your branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Style Guidelines

**Python:**
- Follow PEP 8 style guide
- Use type hints for function signatures
- Maximum line length: 100 characters
- Format code with Black
- Sort imports with isort
- Document functions and classes with docstrings

**TypeScript/React:**
- Follow Airbnb React/TypeScript style guide
- Use functional components with hooks
- Prefer const over let
- Use explicit types (avoid `any`)
- Format with Prettier
- Component files use PascalCase

### Commit Message Format

```
type(scope): Short description

Longer description if needed

Types: feat, fix, docs, style, refactor, test, chore
```

**Examples:**
```
feat(backend): Add support for DOCX file uploads
fix(frontend): Resolve chat interface scroll issue
docs(readme): Update installation instructions
test(api): Add integration tests for upload endpoint
refactor(chat): Simplify query processing logic
```

### Pull Request Process

1. Update README.md with details of significant changes
2. Update documentation for new features
3. Add or update tests for modified functionality
4. Ensure CI/CD pipeline passes all checks
5. Request review from maintainers
6. Address review feedback
7. Squash commits if requested

### Reporting Issues

**Bug Reports Should Include:**
- Clear, descriptive title
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Environment details (OS, Docker version, etc.)
- Relevant logs or screenshots

**Feature Requests Should Include:**
- Clear description of the feature
- Use cases and benefits
- Potential implementation approach
- Any relevant examples or mockups

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Third-Party Licenses

This project uses the following open-source software:
- FastAPI (MIT License)
- Next.js (MIT License)
- Ollama (MIT License)
- Qdrant (Apache 2.0 License)
- LangChain (MIT License)
- Llama 3 (Meta AI License)

---

## Acknowledgments

### Technologies

- [FastAPI](https://fastapi.tiangolo.com/) - Modern, high-performance web framework
- [Next.js](https://nextjs.org/) - React framework for production applications
- [Ollama](https://ollama.ai/) - Local LLM inference platform
- [Qdrant](https://qdrant.tech/) - High-performance vector similarity search engine
- [LangChain](https://www.langchain.com/) - Framework for building LLM applications
- [Llama 3](https://llama.meta.com/) - Meta's open-source large language model
- [Docker](https://www.docker.com/) - Container platform
- [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS framework

### Inspiration

This project draws inspiration from:
- PrivateGPT - Privacy-focused document QA
- LocalGPT - Local LLM document analysis
- AnythingLLM - Multi-model document intelligence
- Quivr - Personal knowledge assistant

---

## Support and Community

### Documentation Resources

- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Frontend Documentation**: [frontend/README.md](frontend/README.md)
- **Project Status**: [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md)
- **Architecture Context**: [CONTEXT.md](CONTEXT.md)

### Getting Help

- **GitHub Issues**: [Report bugs and request features](https://github.com/yaswanthsetty/docu_brain/issues)
- **GitHub Discussions**: [Ask questions and share ideas](https://github.com/yaswanthsetty/docu_brain/discussions)

### Performance Metrics

- **Response Times**: 60-90s first query, 20-40s subsequent (CPU), 5-15s (GPU)
- **GPU Acceleration**: 2-5x speedup with NVIDIA GPU
- **Concurrent Users**: Supports multiple simultaneous requests
- **Document Capacity**: No hard limit (constrained by disk space)
- **Supported Formats**: PDF (additional formats planned)

---

## Roadmap

### Version 1.1 (Planned)
- Multiple file format support (DOCX, TXT, Markdown, HTML)
- Advanced filtering by document name and upload date
- User authentication and multi-tenant support
- Conversation history persistence
- Export chat transcripts (PDF, JSON, Markdown)

### Version 1.2 (Planned)
- Streaming responses for real-time feedback
- Custom prompt templates
- Document preview within UI
- Advanced RAG strategies (HyDE, Multi-Query Retrieval)
- Model fine-tuning support

### Version 2.0 (Future)
- Multi-modal support (images, tables, charts)
- Collaborative workspaces
- API rate limiting and quotas
- Analytics dashboard
- Mobile application (iOS/Android)
- Voice input/output

---

## Quick Reference

### Essential Commands

```bash
# Start entire stack
docker-compose up -d && cd frontend && npm run dev

# Stop all services
docker-compose down
# Press Ctrl+C in frontend terminal

# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f ollama
docker-compose logs -f qdrant

# Restart backend only
docker-compose restart backend

# Clear all data and volumes
docker-compose down -v

# Rebuild all containers
docker-compose up -d --build

# Check system health
curl http://localhost:8000/health

# Update models
docker exec docu-brain-ollama ollama pull llama3
docker exec docu-brain-ollama ollama pull nomic-embed-text

# Monitor resource usage
docker stats
```

### Important URLs

- **Frontend Application**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation (Swagger)**: http://localhost:8000/docs
- **API Documentation (ReDoc)**: http://localhost:8000/redoc
- **Qdrant Dashboard**: http://localhost:6333/dashboard
- **Ollama API**: http://localhost:11434

### Default Configuration

- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 200 characters
- **Retrieval Count**: Top 3 similar chunks
- **LLM Model**: Llama 3 (8B)
- **Embedding Model**: nomic-embed-text (768-dim)
- **Vector Distance**: COSINE similarity
- **Collection Name**: documents

---

## Project Statistics

- **Total Lines of Code**: 2,500+
- **Backend Components**: 15+
- **Frontend Components**: 12
- **API Endpoints**: 4
- **Dependencies**: 25+
- **Docker Services**: 3
- **Kubernetes Manifests**: 8
- **Supported File Formats**: PDF
- **Default AI Models**: Llama 3 8B, Nomic-Embed-Text 768D

---

<div align="center">

**Built with FastAPI, Next.js, Ollama, and Qdrant**

For questions, issues, or contributions, visit the [GitHub repository](https://github.com/yaswanthsetty/docu_brain)

[Report Bug](https://github.com/yaswanthsetty/docu_brain/issues) • [Request Feature](https://github.com/yaswanthsetty/docu_brain/issues) • [Documentation](https://github.com/yaswanthsetty/docu_brain/wiki)

</div>
