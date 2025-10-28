"""
AI Study Assistant - Main Application
Context-Aware Q&A Tool using RAG
"""

import streamlit as st
import os
from dotenv import load_dotenv
from pdf_processor import PDFProcessor
from vector_store import VectorStoreManager
from rag_system import RAGSystem

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

# Initialize session state
if 'documents_processed' not in st.session_state:
    st.session_state.documents_processed = False
if 'vector_store_manager' not in st.session_state:
    st.session_state.vector_store_manager = None
if 'rag_system' not in st.session_state:
    st.session_state.rag_system = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []


def main():
    st.title("📚 AI Study Assistant")
    st.markdown("**Context-Aware Q&A using RAG (Retrieval-Augmented Generation)**")
    st.markdown("Upload your PDFs/notes and ask natural language questions about them!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # OpenAI API Key input
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            value=os.getenv("OPENAI_API_KEY", ""),
            help="Enter your OpenAI API key. Get one at https://platform.openai.com/api-keys"
        )
        
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
        
        # Model selection
        model_name = st.selectbox(
            "Language Model",
            ["gpt-4", "gpt-4-turbo-preview", "gpt-3.5-turbo"],
            index=2,
            help="Choose the OpenAI model to use"
        )
        
        # Temperature slider
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Higher values make output more creative"
        )
        
        st.divider()
        st.markdown("**About**")
        st.markdown("Built with LangChain, FAISS, and OpenAI")
    
    # Main content area
    tab1, tab2 = st.tabs(["📄 Upload Documents", "💬 Chat with Assistant"])
    
    # Tab 1: Document Upload
    with tab1:
        st.header("Upload Your Study Materials")
        st.markdown("Upload PDF files to create a searchable knowledge base")
        
        uploaded_files = st.file_uploader(
            "Choose PDF files",
            type="pdf",
            accept_multiple_files=True,
            help="You can upload multiple PDF files"
        )
        
        if uploaded_files:
            if st.button("Process Documents", type="primary"):
                with st.spinner("Processing documents..."):
                    # Process PDFs
                    pdf_processor = PDFProcessor(chunk_size=1000, chunk_overlap=200)
                    all_chunks = []
                    
                    for uploaded_file in uploaded_files:
                        st.write(f"Processing {uploaded_file.name}...")
                        chunks = pdf_processor.process_uploaded_file(uploaded_file)
                        all_chunks.extend(chunks)
                    
                    if all_chunks:
                        # Create vector store
                        st.info("Creating vector embeddings...")
                        vector_store_manager = VectorStoreManager(
                            embedding_model="openai",
                            use_local=False
                        )
                        vector_store_manager.create_vector_store(all_chunks)
                        
                        # Create RAG system
                        st.info("Setting up RAG system...")
                        rag_system = RAGSystem(
                            vector_store_manager=vector_store_manager,
                            model_name=model_name,
                            use_local_llm=False,
                            temperature=temperature
                        )
                        
                        # Update session state
                        st.session_state.vector_store_manager = vector_store_manager
                        st.session_state.rag_system = rag_system
                        st.session_state.documents_processed = True
                        
                        st.success(f"✅ Successfully processed {len(all_chunks)} chunks from {len(uploaded_files)} document(s)!")
                        st.balloons()
    
    # Tab 2: Chat Interface
    with tab2:
        st.header("Ask Questions About Your Documents")
        
        if not st.session_state.documents_processed:
            st.warning("⚠️ Please upload and process documents first in the 'Upload Documents' tab.")
            st.info("💡 Example questions you can ask:\n- 'What are the main topics covered in the document?'\n- 'Explain the concept of X in detail'\n- 'Summarize the key points'\n- 'What is the conclusion?'")
        else:
            # Display chat history
            chat_container = st.container()
            with chat_container:
                for i, (role, message) in enumerate(st.session_state.chat_history):
                    with st.chat_message(role):
                        st.markdown(message)
            
            # Chat input
            question = st.chat_input("Ask a question about your documents...")
            
            if question:
                # Add user question to chat
                st.session_state.chat_history.append(("user", question))
                st.rerun()
            
            # Process last question if available
            if st.session_state.chat_history and st.session_state.chat_history[-1][0] == "user":
                user_question = st.session_state.chat_history[-1][1]
                
                with st.chat_message("user"):
                    st.markdown(user_question)
                
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        result = st.session_state.rag_system.answer_question(user_question)
                        answer = result["answer"]
                        sources = result["source_documents"]
                        
                        st.markdown(answer)
                        
                        # Display sources
                        if sources:
                            with st.expander("📚 View Sources"):
                                for i, doc in enumerate(sources[:3], 1):
                                    st.markdown(f"**Source {i}:** {doc.metadata.get('source', 'Unknown')}")
                                    st.markdown(doc.page_content[:200] + "...")
                
                # Add assistant response to chat history
                st.session_state.chat_history.append(("assistant", answer))
                st.session_state.chat_history.pop(-2)  # Remove temporary user message
                
                # Clear the input by rerunning
                st.rerun()


if __name__ == "__main__":
    main()

