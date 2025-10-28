"""
Vector Store Module
Manages FAISS vector database for semantic search
"""

import os
import pickle
from typing import List
import faiss
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
import streamlit as st


class VectorStoreManager:
    """Manage FAISS vector store for document embeddings"""
    
    def __init__(self, embedding_model: str = "openai", use_local: bool = False):
        """
        Initialize vector store manager
        
        Args:
            embedding_model: Name of embedding model
            use_local: Whether to use local embeddings (HuggingFace) instead of Allow OpenAI
        """
        self.embedding_model = embedding_model
        self.use_local = use_local
        self.vector_store = None
        self.embeddings = self._initialize_embeddings()
    
    def _initialize_embeddings(self):
        """Initialize embedding model"""
        if self.use_local:
            # Use HuggingFace embeddings (runs locally)
            return HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )
        else:
            # Use OpenAI embeddings
            return OpenAIEmbeddings()
    
    def create_vector_store(self, documents: List[dict]) -> FAISS:
        """
        Create FAISS vector store from documents
        
        Args:
            documents: List of document chunks
            
        Returns:
            FAISS vector store
        """
        try:
            self.vector_store = FAISS.from_documents(
                documents, 
                embedding=self.embeddings
            )
            return self.vector_store
        except Exception as e:
            st.error(f"Error creating vector store: {str(e)}")
            return None
    
    def add_documents(self, documents: List[dict]):
        """Add documents to existing vector store"""
        if self.vector_store is None:
            self.vector_store = self.create_vector_store(documents)
        else:
            self.vector_store.add_documents(documents)
    
    def similarity_search(self, query: str, k: int = 5):
        """
        Perform similarity search on vector store
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of similar document chunks
        """
        if self.vector_store is None:
            return []
        
        try:
            results = self.vector_store.similarity_search_with_score(query, k=k)
            return results
        except Exception as e:
            st.error(f"Error during similarity search: {str(e)}")
            return []
    
    def save_vector_store(self, path: str = "vector_store"):
        """Save vector store to disk"""
        if self.vector_store is not None:
            self.vector_store.save_local(path)
            st.success("Vector store saved successfully!")
    
    def load_vector_store(self, path: str = "vector_store"):
        """Load vector store from disk"""
        try:
            if os.path.exists(path):
                self.vector_store = FAISS.load_local(
                    path, 
                    embeddings=self.embeddings,
                    allow_dangerous_deserialization=True
                )
                st.success("Vector store loaded successfully!")
                return True
        except Exception as e:
            st.warning(f"Could not load vector store: {str(e)}")
        return False

