import os
import glob
from dotenv import load_dotenv
import openai
from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_text_splitters import MarkdownHeaderTextSplitter

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")
qdrant = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"),
)
COLLECTION_NAME = "physical_ai_textbook"

def setup_collection():
    try:
        qdrant.get_collection(COLLECTION_NAME)
        print(f"Collection {COLLECTION_NAME} already exists.")
    except Exception:
        print(f"Creating collection {COLLECTION_NAME}...")
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=1536, # OpenAI text-embedding-3-small dimension
                distance=models.Distance.COSINE
            )
        )

def ingest_docs():
    headers_to_split_on = [
        ("#", "chapter"),
        ("##", "section"),
    ]
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    
    docs_dir = os.path.join(os.path.dirname(__file__), "..", "docs")
    md_files = glob.glob(os.path.join(docs_dir, "**/*.md"), recursive=True)
    
    points = []
    point_id = 1
    
    for file_path in md_files:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Strip Docusaurus frontmatter simply
        if content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                content = parts[2]
                
        chunks = markdown_splitter.split_text(content)
        
        for chunk in chunks:
            text = chunk.page_content
            if not text.strip(): continue
            
            # Embed
            res = openai.embeddings.create(input=text, model="text-embedding-3-small")
            vector = res.data[0].embedding
            
            payload = {
                "text": text,
                "chapter": chunk.metadata.get("chapter", os.path.basename(file_path)),
                "section": chunk.metadata.get("section", "General"),
                "file": file_path
            }
            
            points.append(
                models.PointStruct(
                    id=point_id,
                    vector=vector,
                    payload=payload
                )
            )
            point_id += 1
            print(f"Processed chunk {point_id} from {file_path}")

    if points:
        print(f"Upserting {len(points)} points to Qdrant...")
        qdrant.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )
        print("Done!")

if __name__ == "__main__":
    setup_collection()
    ingest_docs()
