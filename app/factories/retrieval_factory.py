from app.retrieval.pubchem_retriever import PubChemRetriever
from app.retrieval.llm_retriever import LLMRetriever
from app.retrieval.vector_retriever import VectorRetriever


class RetrievalFactory:

    @staticmethod
    def create_pubchem_retriever():
        return PubChemRetriever()

    @staticmethod
    def create_llm_retriever():
        return LLMRetriever()

    @staticmethod
    def create_vector_retriever():
        return VectorRetriever()