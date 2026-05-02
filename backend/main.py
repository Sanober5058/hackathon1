import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import openai
from qdrant_client import QdrantClient
import psycopg2

from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Physical AI RAG Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For dev, restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Clients
openrouter_client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

try:
    qdrant = QdrantClient(
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
    )
except Exception:
    qdrant = None

COLLECTION_NAME = "physical_ai_textbook"

def get_db_connection():
    return psycopg2.connect(os.getenv("NEON_DB_URL"))

class ChatRequest(BaseModel):
    query: str
    user_id: str
    selected_text: Optional[str] = None

def get_user_profile(user_id: str) -> str:
    # Dummy mock for now, replace with Neon DB query
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT background FROM users WHERE id = %s", (user_id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        if row:
            return row[0]
    except Exception as e:
        print("DB Error:", e)
    return "beginner in robotics" # Default

@app.post("/api/chat")
async def chat(req: ChatRequest):
    # 1. Fetch user background
    user_profile = get_user_profile(req.user_id)
    
    # 2. Context retrieval
    if req.selected_text:
        # Contextual mode: answer based ONLY on selected text
        context_str = f"Selected Text: {req.selected_text}"
        system_prompt = f"You are a helpful AI assistant for a robotics textbook. Answer the user's question based ONLY on the provided selected text. The user has a background as a {user_profile}. If the answer is not in the text, say 'I cannot answer this based on the selected text.'"
    else:
        # Standard RAG mode
        try:
            # Embed the query
            res = openai.embeddings.create(input=req.query, model="text-embedding-3-small")
            query_vector = res.data[0].embedding
            
            if qdrant:
                # Search Qdrant
                search_result = qdrant.search(
                    collection_name=COLLECTION_NAME,
                    query_vector=query_vector,
                    limit=3
                )
                for hit in search_result:
                    contexts.append(f"Chapter: {hit.payload.get('chapter', 'Unknown')}\nSection: {hit.payload.get('section', 'Unknown')}\nContent: {hit.payload.get('text', '')}")
            
            context_str = "\n\n---\n\n".join(contexts) if contexts else "No relevant context found in database (or database not connected)."
            system_prompt = f"You are a helpful AI assistant for the textbook 'Physical AI & Humanoid Robotics'. Use the following retrieved sections to answer the user's question. Cite the chapter and section in your answer. The user has a background as a {user_profile}. If you don't know the answer, say you don't know.\n\nRetrieved Context:\n{context_str}"
        except Exception as e:
            # Fallback if embeddings/qdrant fails
            print("RAG Retrieval Failed:", e)
            context_str = "Database connection failed. Answering from general knowledge."
            system_prompt = f"You are a helpful AI assistant for the textbook 'Physical AI & Humanoid Robotics'. You are currently running in fallback mode without the vector database. The user has a background as a {user_profile}."

    # 3. Generate response with OpenRouter
    try:
        completion = openrouter_client.chat.completions.create(
            model="openai/gpt-4o", # OpenRouter model routing
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": req.query}
            ],
            temperature=0.3,
            max_tokens=1000
        )
        return {"answer": completion.choices[0].message.content, "context_used": context_str}
    except Exception as e:
        print("LLM Error:", e)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
