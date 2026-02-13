import os

import chromadb


class ChromaDBClient:
    def __init__(self):
        self.chroma_client = chromadb.PersistentClient(path=os.path.join(os.getcwd(), "chroma_db"))

    def query(self, query_text, collection_name, n_results=1):
        collection = self.chroma_client.get_collection(collection_name)

        results = collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results["documents"], results["metadatas"]