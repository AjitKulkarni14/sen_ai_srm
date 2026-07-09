import os

from app.rag.chunker import chunk_text

def load_knowledge_base():

    knowledge_chunks = []

    knowledge_dir = "knowledge_base"

    for filename in os.listdir(knowledge_dir):

        filepath = os.path.join(
            knowledge_dir,
            filename
        )

        with open(filepath, "r", encoding="utf-8") as f:

            content = f.read()

        chunks = chunk_text(content)

        for chunk in chunks:

            knowledge_chunks.append({
                "source": filename,
                "text": chunk
            })

    return knowledge_chunks