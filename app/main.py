"""
Docu-Brain: Privacy-first RAG platform with local LLM inference.
"""
import os
import sys
import tempfile
from pathlib import Path
from typing import Optional
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import httpx

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import Qdrant
from langchain.chains import RetrievalQA
from qdrant_client import QdrantClient


# Environment configuration
QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
COLLECTION_NAME = "documents"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


async def validate_services():
    """Validate all required services are available."""
    logger.info("🚀 Starting Docu-Brain API...")
    
    # Check Qdrant
    logger.info("📊 Checking Qdrant connection...")
    try:
        client = QdrantClient(url=QDRANT_URL, timeout=5)
        client.get_collections()
        logger.info("✅ Qdrant connected")
    except Exception as e:
        logger.error(f"❌ FATAL: Qdrant is not accessible at {QDRANT_URL}")
        logger.error(f"   Error: {str(e)}")
        logger.error("   Please ensure Qdrant container is running")
        sys.exit(1)
    
    # Check Ollama
    logger.info("🤖 Checking Ollama connection...")
    try:
        async with httpx.AsyncClient(timeout=10.0) as http_client:
            response = await http_client.get(f"{OLLAMA_BASE_URL}/api/tags")
            if response.status_code == 200:
                models_data = response.json()
                available_models = [m["name"] for m in models_data.get("models", [])]
                logger.info("✅ Ollama connected")
                
                # Verify required models
                logger.info("🔍 Verifying required models...")
                required_models = ["llama3", "nomic-embed-text"]
                missing_models = [
                    model for model in required_models 
                    if not any(model in avail for avail in available_models)
                ]
                
                if missing_models:
                    logger.error(f"❌ FATAL: Required models not found: {missing_models}")
                    logger.error("   Available models:", available_models)
                    logger.error("   Please run: docker-compose up ollama-init")
                    sys.exit(1)
                
                logger.info(f"✅ All models available: {required_models}")
            else:
                raise Exception(f"Unexpected status code: {response.status_code}")
    except Exception as e:
        logger.error(f"❌ FATAL: Ollama is not accessible at {OLLAMA_BASE_URL}")
        logger.error(f"   Error: {str(e)}")
        logger.error("   Please ensure Ollama container is running")
        sys.exit(1)
    
    logger.info("🎉 Docu-Brain API ready!")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown."""
    # Startup
    await validate_services()
    yield
    # Shutdown
    logger.info("Shutting down Docu-Brain API...")


app = FastAPI(
    title="Docu-Brain API",
    description="Private RAG platform for document Q&A",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models
class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str
    source_documents: Optional[list] = None


class HealthResponse(BaseModel):
    status: str
    qdrant_connected: bool
    ollama_connected: bool
    models_available: dict


# Dependency injection for vector store
async def get_vector_store() -> Qdrant:
    """
    Initialize and return the Qdrant vector store with Ollama embeddings.
    Uses dependency injection to avoid loading models at startup.
    Automatically creates the collection if it doesn't exist.
    """
    try:
        embeddings = OllamaEmbeddings(
            model="nomic-embed-text",
            base_url=OLLAMA_BASE_URL
        )
        
        client = QdrantClient(url=QDRANT_URL)
        
        # Check if collection exists, create if not
        collections = client.get_collections().collections
        collection_exists = any(col.name == COLLECTION_NAME for col in collections)
        
        if not collection_exists:
            # Create collection with vector size matching nomic-embed-text (768 dimensions)
            from qdrant_client.models import Distance, VectorParams
            client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(size=768, distance=Distance.COSINE)
            )
        
        vector_store = Qdrant(
            client=client,
            collection_name=COLLECTION_NAME,
            embeddings=embeddings
        )
        
        return vector_store
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Failed to initialize vector store: {str(e)}"
        )


async def check_ollama_health() -> dict:
    """Check if Ollama is running and models are available."""
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # Check if Ollama is responding
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            if response.status_code == 200:
                models_data = response.json()
                available_models = [m["name"] for m in models_data.get("models", [])]
                
                required_models = ["llama3", "nomic-embed-text"]
                models_status = {
                    model: any(model in avail for avail in available_models)
                    for model in required_models
                }
                
                return {
                    "connected": True,
                    "models": models_status
                }
            else:
                return {
                    "connected": False,
                    "error": f"Unexpected status code: {response.status_code}",
                    "models": {}
                }
    except Exception as e:
        return {
            "connected": False,
            "error": str(e),
            "models": {}
        }


async def check_qdrant_health() -> bool:
    """Check if Qdrant is accessible."""
    try:
        client = QdrantClient(url=QDRANT_URL, timeout=5)
        # Try to get collections list
        client.get_collections()
        return True
    except Exception:
        return False


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint."""
    return {
        "message": "Docu-Brain API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "upload": "/upload-doc",
            "chat": "/chat"
        }
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify all services are operational.
    Checks Qdrant connectivity and Ollama model availability.
    """
    qdrant_ok = await check_qdrant_health()
    ollama_status = await check_ollama_health()
    
    all_healthy = (
        qdrant_ok and 
        ollama_status.get("connected", False) and
        all(ollama_status.get("models", {}).values())
    )
    
    return HealthResponse(
        status="healthy" if all_healthy else "degraded",
        qdrant_connected=qdrant_ok,
        ollama_connected=ollama_status.get("connected", False),
        models_available=ollama_status.get("models", {})
    )


@app.post("/upload-doc", tags=["Documents"])
async def upload_document(
    file: UploadFile = File(...),
    vector_store: Qdrant = Depends(get_vector_store)
):
    """
    Upload and process a PDF document.
    
    Pipeline:
    1. Save uploaded file temporarily
    2. Extract text using PyPDFLoader
    3. Chunk text with RecursiveCharacterTextSplitter
    4. Generate embeddings and store in Qdrant
    """
    # Validate file type
    if not file.filename or not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )
    
    try:
        # Save uploaded file to temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        try:
            # Load and extract text from PDF
            loader = PyPDFLoader(tmp_path)
            documents = loader.load()
            
            if not documents:
                raise HTTPException(
                    status_code=400,
                    detail="No text could be extracted from PDF"
                )
            
            # Split documents into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=CHUNK_SIZE,
                chunk_overlap=CHUNK_OVERLAP,
                length_function=len,
            )
            chunks = text_splitter.split_documents(documents)
            
            # Add metadata
            for i, chunk in enumerate(chunks):
                chunk.metadata["source"] = file.filename
                chunk.metadata["chunk_id"] = i
            
            # Store in vector database
            await vector_store.aadd_documents(chunks)
            
            return {
                "status": "success",
                "filename": file.filename,
                "chunks_created": len(chunks),
                "message": f"Successfully processed {file.filename}"
            }
            
        finally:
            # Clean up temporary file
            Path(tmp_path).unlink(missing_ok=True)
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing document: {str(e)}"
        )


@app.delete("/clear-documents", tags=["Documents"])
async def clear_documents():
    """
    Clear all documents from the Qdrant collection.
    This removes all previously uploaded documents and their embeddings.
    """
    try:
        client = QdrantClient(url=QDRANT_URL)
        
        # Check if collection exists
        collections = client.get_collections().collections
        collection_exists = any(col.name == COLLECTION_NAME for col in collections)
        
        if collection_exists:
            # Delete the collection
            client.delete_collection(collection_name=COLLECTION_NAME)
            
            # Recreate empty collection
            from qdrant_client.models import Distance, VectorParams
            client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(size=768, distance=Distance.COSINE)
            )
            
            return {
                "status": "success",
                "message": "All documents cleared successfully"
            }
        else:
            return {
                "status": "success",
                "message": "No documents to clear"
            }
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error clearing documents: {str(e)}"
        )


@app.post("/chat", response_model=QueryResponse, tags=["Chat"])
async def chat(
    query: QueryRequest,
    vector_store: Qdrant = Depends(get_vector_store)
):
    """
    Ask questions about uploaded documents.
    
    Pipeline:
    1. Generate embedding for the query
    2. Retrieve top-k relevant chunks from Qdrant
    3. Construct prompt with context
    4. Generate answer using Llama3 via Ollama
    """
    try:
        # Check if collection has documents
        client = QdrantClient(url=QDRANT_URL)
        collection_info = client.get_collection(COLLECTION_NAME)
        
        if collection_info.points_count == 0:
            raise HTTPException(
                status_code=400,
                detail="No documents have been uploaded yet. Please upload at least one PDF document before asking questions."
            )
        
        # Initialize LLM
        llm = ChatOllama(
            model="llama3",
            base_url=OLLAMA_BASE_URL,
            temperature=0.1,
        )
        
        # Create retriever
        retriever = vector_store.as_retriever(
            search_kwargs={"k": 3}
        )
        
        # Create RetrievalQA chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True,
        )
        
        # Execute query
        result = await qa_chain.ainvoke({"query": query.question})
        
        # Check if retrieval returned any documents
        if not result.get("source_documents"):
            raise HTTPException(
                status_code=404,
                detail="No relevant information found in the uploaded documents. Try rephrasing your question or upload more relevant documents."
            )
        
        # Format source documents
        sources = []
        for doc in result["source_documents"]:
            sources.append({
                "content": doc.page_content[:200] + "...",
                "source": doc.metadata.get("source", "Unknown"),
                "page": doc.metadata.get("page", "N/A")
            })
        
        return QueryResponse(
            answer=result["result"],
            source_documents=sources
        )
    
    except HTTPException:
        raise
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Ollama request timed out. The model may be processing a complex query or is under heavy load. Please try again."
        )
    except Exception as e:
        error_msg = str(e).lower()
        
        # Specific error messages for common issues
        if "connection" in error_msg or "refused" in error_msg:
            raise HTTPException(
                status_code=503,
                detail="Cannot connect to Ollama service. Please ensure the Ollama container is running."
            )
        elif "timeout" in error_msg:
            raise HTTPException(
                status_code=504,
                detail="Request timed out while processing your question. Please try again with a simpler query."
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Error processing query: {str(e)}"
            )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
