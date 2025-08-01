from neo4j import GraphDatabase
from src.config.settings import settings

class Neo4jGraph:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            settings.NEO4J_URI,
            auth=(settings.NEO4J_USERNAME, settings.NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    def add_document_with_chunks(self, filename: str, chunks: list):
        with self.driver.session() as session:
            doc_id = session.write_transaction(self._create_document_node, filename)
            for idx, chunk in enumerate(chunks):
                session.write_transaction(self._create_chunk_node, doc_id, idx, chunk)

    @staticmethod
    def _create_document_node(tx, filename):
        result = tx.run(
            """
            MERGE (d:Document {filename: $filename})
            RETURN id(d) AS doc_id
            """, filename=filename
        )
        return result.single()["doc_id"]

    @staticmethod
    def _create_chunk_node(tx, doc_id, chunk_index, chunk_text):
        tx.run(
            """
            MATCH (d) WHERE id(d) = $doc_id
            CREATE (c:Chunk {
                index: $chunk_index,
                text: $chunk_text
            })-[:CHUNK_OF]->(d)
            """,
            doc_id=doc_id,
            chunk_index=chunk_index,
            chunk_text=chunk_text
        )
