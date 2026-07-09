from sqlalchemy import text

from app.rag.embedder import generate_embedding


async def retrieve_relevant_chunks(db, query, limit=3):

    query_embedding = generate_embedding(query)

    sql = text("""
        SELECT
            source_doc,
            chunk_text,
            embedding <=> :embedding AS distance
        FROM knowledge_chunks
        ORDER BY embedding <=> :embedding
        LIMIT :limit
    """)

    result = await db.execute(
        sql,
        {
            "embedding": str(query_embedding),
            "limit": limit
        }
    )

    rows = result.fetchall()

    chunks = []

    for row in rows:

        chunks.append({
            "source_doc": row.source_doc,
            "chunk_text": row.chunk_text,
            "distance": row.distance
        })

    return chunks