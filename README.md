# 📚 AI Study Assistant - Context-Aware Q&A Tool

A powerful web application that lets students upload PDFs/notes and ask natural-language questions about them using **Retrieval-Augmented Generation (RAG)**.

## ✨ Features

- 📄 **PDF Processing**: Upload and process multiple PDF documents
- 🔍 **Semantic Search**: Find relevant information using vector embeddings (FAISS)
- 💬 **Natural Language Q&A**: Ask questions in plain English
- 🧠 **Context-Aware Answers**: Get accurate answers based on your uploaded documents
- 🎯 **Source Citations**: View which parts of documents inform the answers
- 🌐 **Easy Interface**: Clean, modern Streamlit UI

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **LLM**: OpenAI GPT (GPT-3.5/GPT-4)
- **Embeddings**: OpenAI Embeddings / HuggingFace (local option)
- **Vector Store**: FAISS
- **RAG Framework**: LangChain
- **PDF Processing**: PyPDF

## 📋 Prerequisites

- Python 3.8+
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))
- pip package manager

## 🚀 Installation

1. **Clone the repository**
   ```bash
   cd "AI Study Assistant Context Aware Chatbot"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_actual_api_key_here
     ```

## 🎯 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Upload Documents**
   - Go to the "Upload Documents" tab
   - Click "Choose PDF files" and select your study materials
   - Click "Process Documents"
   - Wait for processing to complete

3. **Ask Questions**
   - Navigate to the "Chat with Assistant" tab
   - Type your question in the chat input
   - Get instant, context-aware answers!

## 💡 Example Questions

- "What are the main topics covered in chapter 2?"
- "Explain the concept of neural networks in detail"
- "Summarize the key findings from the research paper"
- "What methodology was used in this experiment?"
- "List all the important formulas discussed"

## 🎨 Application Structure

```
AI Study Assistant Context Aware Chatbot/
├── app.py                  # Main Streamlit application
├── pdf_processor.py        # PDF processing and chunking
├── vector_store.py         # FAISS vector store management
├── rag_system.py           # RAG implementation for Q&A
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🔧 Configuration Options

### Model Selection
Choose from different OpenAI models:
- GPT-4 (most powerful)
- GPT-4 Turbo
- GPT-3.5 Turbo (faster, more affordable)

### Temperature Control
Adjust creativity/temperature (0.0-1.0):
- Lower values (0.2-0.5): More focused, deterministic
- Higher values (0.7-1.0): More creative, diverse

### Chunking Parameters
- Chunk Size: 1000 characters
- Overlap: 200 characters

## 🎓 How It Works

1. **Document Processing**: PDFs are parsed and split into manageable chunks
2. **Embedding Generation**: Text chunks are converted to vector embeddings
3. **Vector Storage**: Embeddings are stored in FAISS for efficient similarity search
4. **Query Processing**: User questions are embedded and matched against stored vectors
5. **Context Retrieval**: Most relevant chunks are retrieved
6. **Answer Generation**: LLM generates answers based on retrieved context

## 🌟 Use Cases

- 📖 Study for exams with your lecture notes
- 📝 Research papers summarization
- 📚 Textbook comprehension
- 🎓 Academic writing assistance
- 📊 Technical documentation navigation

## ⚙️ Advanced Setup (Optional)

### Using Local Models

To use local models instead of OpenAI:

1. Install additional dependencies:
   ```bash
   pip install transformers torch sentence-transformers
   ```

2. Modify `app.py` to set `use_local=True` in VectorStoreManager and RAGSystem

### Custom Chunking Strategy

Edit `pdf_processor.py` to adjust:
- `chunk_size`: Size of text chunks
- `chunk_overlap`: Overlap between chunks

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests!

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [LangChain](https://www.langchain.com/)
- Vector search powered by [FAISS](https://github.com/facebookresearch/faiss)
- AI capabilities via [OpenAI](https://openai.com/)
- UI built with [Streamlit](https://streamlit.io/)

## 💡 Future Enhancements

- [ ] Support for multiple file formats (Word, TXT, Markdown)
- [ ] Conversation memory and follow-up questions
- [ ] Document summarization
- [ ] Export chat history
- [ ] Multi-language support
- [ ] Batch question processing
- [ ] Advanced filtering and search options

---

**Happy Studying! 🎓**

科
