"""
RAG System Module
Retrieval-Augmented Generation for context-aware Q&A
"""

from typing import List, Optional
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import streamlit as st
from vector_store import VectorStoreManager


class RAGSystem:
    """Retrieval-Augmented Generation system for answering questions"""
    
    def __init__(
        self, 
        vector_store_manager: VectorStoreManager,
        model_name: str = "gpt-3.5-turbo",
        use_local_llm: bool = False,
        temperature: float = 0.7
    ):
        """
        Initialize RAG system
        
        Args:
            vector_store_manager: Manager for vector store
            model_name: Name of the language model
            use_local_llm: Whether to use local LLM instead of OpenAI
            temperature: Temperature for model generation
        """
        self.vector_store_manager = vector_store_manager
        self.model_name = model_name
        self.use_local_llm = use_local_llm
        self.llm = self._initialize_llm(temperature)
        self.qa_chain = None
        self._setup_qa_chain()
    
    def _initialize_llm(self, temperature: float):
        """Initialize language model"""
        if self.use_local_llm:
            # For local models, you can use HuggingFacePipeline
            # This is a placeholder - you'd need to set up the actual pipeline
            st.warning("Local LLM support needs additional setup. Using OpenAI for now.")
            return ChatOpenAI(
                model_name=self.model_name,
                temperature=temperature
            )
        else:
            return ChatOpenAI(
                model_name=self.model_name,
                temperature=temperature
            )
    
    def _setup_qa_chain(self):
        """Setup QA chain with custom prompt"""
        if self.vector_store_manager.vector_store is None:
            return
        
        # Custom prompt template for context-aware answers
        prompt_template = """Use the following pieces of context to answer the question at the end.
        If you don't know the answer, just say that you don't know, don't try to make up an answer.
        Provide detailed and comprehensive answers based on the context provided.

        Context: {context}

        Question: {question}
        
        Answer:"""

        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )

        # Create QA chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_store_manager.vector_store.as_retriever(
                search_kwargs={"k": 5}
            ),
            chain_type_kwargs={"prompt": PROMPT},
            return_source_documents=True
        )
    
    def answer_question(self, question: str) -> dict:
        """
        Answer a question using RAG
        
        Args:
            question: User's question
            
        Returns:
            Dictionary containing answer and source documents
        """
        if self.qa_chain is None:
            return {
                "answer": "Please upload and process documents first.",
                "source_documents": []
            }
        
        try:
            result = self.qa_chain.invoke({"query": question})
            return {
                "answer": result["result"],
                "source_documents": result.get("source_documents", [])
            }
        except Exception as e:
            st.error(f"Error generating answer: {str(e)}")
            return {
                "answer": f"I encountered an error: {str(e)}",
                "source_documents": []
            }

