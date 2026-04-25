# question-paper-generator
# Question Paper RAG Generator

This project implements a Retrieval-Augmented Generation (RAG) system for automatically generating question papers from syllabus PDFs. It uses topic modeling, vector embeddings, and a large language model to create structured exam papers.

## Architecture Overview

The system consists of a aFastAPI web service that processes PDF syllabi and generates question papers based on predefined blueprints.

### Core Components

#### 1. PDF Processing (`pdf_utils/`)
- **extract_text.py**: Extracts text content from uploaded PDF files using pdfplumber library.
- **Process**: Reads PDF pages sequentially, extracts text, and concatenates into a single string.

#### 2. RAG System (`rag/`)
- **embeddings.py**: Creates vector embeddings for text chunks using SentenceTransformers (all-MiniLM-L6-v2 model).
- **topic_modeling.py**: Clusters embeddings using K-means to identify topics (default: 8 topics).
- **vector_store.py**: Manages ChromaDB vector database for storing and retrieving text chunks with topic metadata.
  - Stores documents with embeddings and topic IDs as metadata.
  - Provides retrieval by topic or semantic similarity.
  - Tracks topic importance (chunk counts per topic).

#### 3. Question Paper Generation
- **exam_blueprint.py**: Defines question paper structure with different question types (objective, short, brief, long, case) and their configurations (marks, count, difficulty).
- **topic_allocator.py**: Allocates topics to question types based on importance scores (more important topics get harder questions).
- **master_prompt.py**: Constructs a comprehensive prompt for the LLM that includes context for each section and generation rules.
- **single_call_generator.py**: Makes a single LLM call to generate the entire question paper.
- **generator.py**: Interfaces with Ollama (llama3.2 model) for text generation via HTTP API.
- **prompts.py**: Builds individual question prompts (used in multi-call approach, but current implementation uses single-call).

#### 4. API Service (`main.py`)
FastAPI application with endpoints:
- `POST /upload-content-pdf`: Uploads syllabus PDF, extracts text, chunks it, embeds, clusters topics, and stores in vector database.
- `POST /generate-paper`: Generates full question paper using the indexed syllabus.

### Workflow

1. **Upload Syllabus**:
   - PDF uploaded via API
   - Text extracted and split into 800-character chunks
   - Chunks embedded into vectors
   - Vectors clustered into topics
   - Chunks stored in ChromaDB with topic metadata

2. **Generate Question Paper**:
   - Retrieve topic importance from vector store
   - Load default exam blueprint (configurable question types)
   - Allocate topics to question types based on importance
   - Retrieve relevant context chunks for each section
   - Build master prompt with section-specific contexts and rules
   - Single LLM call generates entire formatted question paper

### Dependencies

- FastAPI: Web framework
- pdfplumber: PDF text extraction
- sentence-transformers: Text embeddings
- chromadb: Vector database
- scikit-learn: Topic clustering
- requests: HTTP client for Ollama
- Ollama: Local LLM server (llama3.2 model)

### Configuration

- Default blueprint: 1 objective (1 mark), 1 short (2 marks), 1 brief (4 marks), 1 long (8 marks), 1 case (10 marks)
- Topic clustering: 8 topics by default
- Chunk size: 800 characters
- Embedding model: all-MiniLM-L6-v2
- LLM: llama3.2 via Ollama (localhost:11434)

### Top-level Files

- **paper_formatter.py**: Legacy question paper formatting utility
- **question_generator.py**: Legacy multi-call question generation approach
- **rag.ipynb**: Jupyter notebook for dependency installation and basic imports

### Usage

1. Start Ollama server with llama3.2 model
2. Run the FastAPI app: `uvicorn main:app --reload`
3. Upload syllabus PDF to `/upload-content-pdf`
4. Generate question paper via `/generate-paper`

The system ensures topic coverage, difficulty progression, and structured question paper generation from syllabus content.