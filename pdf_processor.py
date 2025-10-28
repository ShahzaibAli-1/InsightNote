"""
PDF Processing Module
Handles PDF upload, text extraction, and chunking for RAG
"""

import os
from typing import List, Optional
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
import streamlit as st


class PDFProcessor:
    """Process PDF files and split them into chunks for vector storage"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """
        Initialize PDF processor
        
        Args:
            chunk_size: Size of text chunks for embedding
            chunk_overlap: Overlap between chunks for context preservation
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
        )
    
    def extract_text_from_pdf(self, pdf_path: str) -> List[dict]:
        """
        Extract and chunk text from PDF file
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            List of document chunks
        """
        try:
            loader = PyPDFLoader(pdf_path)
            documents = loader.load()
            
            # Split documents into chunks
            chunks = self.text_splitter.split_documents(documents)
            
            # Add metadata
            for i, chunk in enumerate(chunks):
                chunk.metadata['chunk_index'] = i
                chunk.metadata['source'] = os.path.basename(pdf_path)
            
            return chunks
            
        except Exception as e:
            st.error(f"Error processing PDF: {str(e)}")
            return []
    
    def process_uploaded_file(self, uploaded_file) -> List[dict]:
        """
        Process uploaded PDF file from Streamlit
        
        Args:
            uploaded_file: Streamlit uploaded file object
            
        Returns:
            List of document chunks
        """
        # Save uploaded file temporarily
        temp_path = os.path.join("temp_docs", uploaded_file.name)
        os.makedirs("temp_docs", exist_ok=True)
        
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Extract text and chunk
        chunks = self.extract_text_from_pdf(temp_path)
        
        # Clean up temp file
        os.remove(temp_path)
        
        return chunks

