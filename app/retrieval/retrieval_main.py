from app.factories.retrieval_factory import RetrievalFactory


class RetrievalManager:

    def fetch(self, chemical_name: str):

        pubchem = (RetrievalFactory.create_pubchem_retriever())

        llm = (
            RetrievalFactory.create_llm_retriever()
        )

        chemical = pubchem.fetch(chemical_name)

        chemical = llm.enrich(chemical)

        return chemical