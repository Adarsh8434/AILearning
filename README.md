# AI Learning Journey 🚀

### Exploring Artificial Intelligence by Building, Experimenting, and Implementing

Welcome to my **AI Learning Repository**! 

This repository documents my hands-on journey into Artificial Intelligence, Large Language Models (LLMs), and modern AI application development.

Instead of only studying theoretical concepts, I believe in learning by implementing them. Here, I explore AI concepts, build small practical implementations, experiment with different approaches, and continuously improve my understanding.

The repository is actively evolving as I learn and explore new AI technologies.

---

## 🎯 What I'm Learning

My current focus areas include:

- **Large Language Models (LLMs):** Understanding how LLMs work and integrating them into Python applications.
- **Prompt Engineering:** Designing effective prompts to guide model responses.
- **Function Calling (Tool Calling):** Enabling LLMs to interact with external functions and tools.
- **Conversation Memory:** Implementing chat history and persistent conversations.
- **Embeddings:** Converting text into numerical vectors for semantic understanding.
- **Vector Databases:** Exploring vector storage and similarity-based retrieval.
- **Retrieval-Augmented Generation (RAG):** Connecting LLMs with external knowledge sources to generate context-aware responses.
- **AI Agents:** Exploring how LLMs can use tools to perform tasks.

## 🛠️ Practical Implementations

### 1. AI Assistant with Function Calling

Building a Python-based AI assistant using an OpenAI-compatible API.

**Implemented concepts:**
- Streaming LLM responses.
- Function and tool calling.
- Dynamic tool execution.
- Current date and time retrieval.
- Weather information retrieval.
- Integrating external functions with LLM responses.

### 2. Conversation Memory

Exploring how an AI assistant can maintain context across multiple conversations.

**Implemented concepts:**
- Saving chat history in JSON files.
- Loading previously saved conversations.
- Listing existing conversations.
- Resuming previous chats.
- Maintaining conversation context.

### 3. Embeddings and Semantic Search

Learning how text can be represented as numerical vectors and compared based on semantic similarity.

**Implemented concepts:**
- Generating text embeddings.
- Splitting documents into smaller chunks.
- Calculating cosine similarity.
- Ranking search results based on similarity.
- Storing and retrieving vector representations.

### 4. Retrieval-Augmented Generation (RAG)

Implementing a basic RAG pipeline to retrieve relevant information from a custom knowledge base.

**Current implementation covers:**
- Loading text documents from a knowledge base.
- Splitting documents into chunks.
- Generating embeddings for each chunk.
- Storing embeddings in a JSON-based vector store.
- Converting user queries into embeddings.
- Retrieving relevant chunks using cosine similarity.

### 5. ChromaDB Exploration

Experimenting with ChromaDB as a vector database.

**Exploring:**
- Creating persistent vector collections.
- Storing documents and embeddings.
- Performing similarity-based searches.
- Retrieving relevant documents using query embeddings.

---

## 💻 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development language |
| OpenAI SDK | LLM and embedding API integration |
| OpenAI-compatible APIs | Model connectivity |
| NumPy | Vector operations and cosine similarity |
| ChromaDB | Vector database exploration |
| Requests | External API requests |
| JSON | Conversation and vector data storage |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## 📂 Repository Structure

```text
AILearning/
│
├── Knowledge_Base/          # Knowledge base documents
│
├── chat_history/            # Saved conversations
│
├── chromadbStorage/         # Persistent ChromaDB data
│
├── code_snippets/           # Learning code snippets
│
├── utilities/               # Reusable utility functions
│
├── chroma_simple.py         # ChromaDB implementation
├── rag.py                   # Basic RAG implementation
├── memory.py                # Conversation memory
├── simple_ai_assistance.py  # AI assistant implementation
├── tools.py                 # Tool/function calling
│
├── .env                     # Local environment configuration
└── README.md
```

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Adarsh8434/AILearning.git

cd AILearning
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

Install the libraries used by the implementations:

```bash
pip install openai python-dotenv requests numpy chromadb
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
BASE_URL=your_api_base_url
API_KEY=your_api_key
MODEL=your_chat_model
EMBED_MODEL=your_embedding_model

KB_FOLDER=Knowledge_Base
VECTOR_STORE_FILE=vector_store.json
CHAT_FOLDER=chat_history
```

Replace the placeholder values with your actual API configuration and supported model names.

**Important:** Never upload API keys or other secrets to GitHub.

### 5. Run the Implementations

Run individual Python files depending on what you want to explore:

```bash
python simple_ai_assistance.py
```

```bash
python rag.py
```

```bash
python chroma_simple.py
```

Some implementations may require additional configuration or dependencies.

---

## 📚 Learning Approach

I follow a practical learning approach:

1. Understand the underlying concept.
2. Explore how it works internally.
3. Implement a basic version using Python.
4. Experiment with different approaches.
5. Debug issues and improve the implementation.
6. Explore how the concept can be used in real-world AI applications.

## 🗺️ What's Next?

My learning roadmap includes:

- [x] Basic LLM API integration
- [x] Streaming responses
- [x] Function calling
- [x] Conversation memory
- [x] Text embeddings
- [x] Basic semantic search
- [x] Basic RAG implementation
- [x] ChromaDB experimentation
- [ ] Advanced RAG techniques
- [ ] Better document chunking strategies
- [ ] Hybrid search and reranking
- [ ] AI agents and multi-step tool execution
- [ ] Building more practical AI applications

*This roadmap is continuously updated as I make progress.*

---

## 👨‍💻 About Me

I'm **Adarsh Kumar Choubey**, a Computer Science postgraduate interested in software development and Artificial Intelligence.

My primary development background is in Java, Spring Boot, and backend development. I'm expanding my knowledge into Python and AI engineering to understand how intelligent applications are designed and built.

I enjoy learning new technologies, solving problems, experimenting with code, and turning concepts into working implementations.

**My goal:** To develop a strong understanding of AI engineering by building practical applications rather than limiting myself to theoretical knowledge.

### Connect With Me

- **GitHub:** [Adarsh8434](https://github.com/Adarsh8434)
- **LinkedIn:** [Connect with me](https://www.linkedin.com/in/adarshku/)

---

⭐ If you find this repository useful, feel free to explore it, star it, or share your suggestions.

**Learning never stops. Building never stops. 🚀**
