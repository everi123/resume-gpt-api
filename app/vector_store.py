import os
import numpy as np
import pickle
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from sklearn.feature_extraction.text import TfidfVectorizer
from app.config import settings

class SimpleTFIDFEmbeddings(Embeddings):
    """Simple TF-IDF based embeddings - no external API needed"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=384)
        self.is_fitted = False
        self.corpus = []
    
    def embed_documents(self, texts):
        """Embed a list of documents"""
        self.corpus.extend(texts)
        if not self.is_fitted:
            self.vectorizer.fit(self.corpus)
            self.is_fitted = True
        vectors = self.vectorizer.transform(texts).toarray()
        return vectors.tolist()
    
    def embed_query(self, text):
        """Embed a single query"""
        if not self.is_fitted:
            raise ValueError("Vectorizer not fitted. Call embed_documents first.")
        vector = self.vectorizer.transform([text]).toarray()[0]
        return vector.tolist()
    
    def save_vectorizer(self, path):
        """Save the fitted vectorizer"""
        vectorizer_path = os.path.join(path, "vectorizer.pkl")
        with open(vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
    
    def load_vectorizer(self, path):
        """Load a fitted vectorizer"""
        vectorizer_path = os.path.join(path, "vectorizer.pkl")
        if os.path.exists(vectorizer_path):
            with open(vectorizer_path, 'rb') as f:
                self.vectorizer = pickle.load(f)
                self.is_fitted = True
                return True
        return False

def get_embeddings():
    # Use simple TF-IDF embeddings (no external API needed)
    return SimpleTFIDFEmbeddings()

def build_index(chunks):
    """Builds and saves the FAISS index."""
    embeddings = get_embeddings()
    
    print("Building FAISS index from documents...")
    try:
        vector_store = FAISS.from_documents(chunks, embeddings)
        vector_store.save_local(settings.INDEX_PATH)
        # Save the vectorizer state
        embeddings.save_vectorizer(settings.INDEX_PATH)
        print("Index built and saved successfully.")
        return vector_store
    except Exception as e:
        print(f"Failed to build FAISS index: {e}")
        raise e

def load_index():
    """Loads the FAISS index from disk."""
    embeddings = get_embeddings()
    if os.path.exists(settings.INDEX_PATH):
        # Load the vectorizer state first
        if embeddings.load_vectorizer(settings.INDEX_PATH):
            return FAISS.load_local(settings.INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    return None

def get_retriever():
    """Returns the retriever from the vector store."""
    vector_store = load_index()
    if not vector_store:
        # If index doesn't exist, we might need to build it or raise error
        # For simplicity, we assume it's built on startup
        raise ValueError("Index not found. Please build it first.")
    
    return vector_store.as_retriever(search_kwargs={"k": 3})
