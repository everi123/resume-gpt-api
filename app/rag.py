from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from app.config import settings
from app.vector_store import get_retriever
from app.prompt import get_prompt

class ResumeRAG:
    def __init__(self):
        self.llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",
            temperature=0,
            api_key=settings.GROQ_API_KEY
        )
        self.retriever = get_retriever()
        self.prompt = get_prompt()
        self.parser = StrOutputParser()
        
        self.chain = (
            {"context": self.retriever, "question": RunnablePassthrough()}
            | self.prompt
            | self.llm
            | self.parser
        )
    
    def ask(self, question: str) -> str:
        return self.chain.invoke(question)
