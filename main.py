from fastapi import FastAPI, HTTPException, Query
from typing import List, Dict, Any
import time
import numpy as np
import faiss
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os
from llm_service import run_fake_llm
from models import PromptRequest, PromptResponse, SimilarRequest

app = FastAPI(
    title="LLM Prompt Microservice",
    description="Microservicio para procesar prompts con LLM simulado y búsqueda de similitud",
    version="1.0.0"
)

prompts_storage: List[Dict] = []
vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
index = None
vectors = None

def update_faiss_index():
    global index, vectors
    
    if len(prompts_storage) == 0:
        return
    
    prompt_texts = [item["prompt"] for item in prompts_storage]
    
    try:

        vectors = vectorizer.fit_transform(prompt_texts).toarray().astype('float32')
        dimension = vectors.shape[1]
        index = faiss.IndexFlatIP(dimension)
        
        faiss.normalize_L2(vectors)
        index.add(vectors)
        
    except Exception as e:
        print(f"Error updating FAISS index: {e}")

#GET a /
@app.get("/")
async def root():
    return {
        "message": "LLM Prompt Microservice",
        "version": "1.0.0",
        "endpoints": ["/prompt", "/similar"],
        "total_prompts": len(prompts_storage),
        "index_ready": index is not None
    }

#POST a /prompt
@app.post("/prompt", response_model=PromptResponse)
async def process_prompt(request: PromptRequest):

    try:
        llm_response = run_fake_llm(request.prompt)
        
        prompt_record = {
            "id": len(prompts_storage) + 1,
            "prompt": request.prompt,
            "response": llm_response,
            "timestamp": datetime.now().isoformat()
        }
        
        prompts_storage.append(prompt_record)
        
        update_faiss_index()
        
        return PromptResponse(**prompt_record)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando prompt: {str(e)}")

#GET a /similar
@app.get("/similar")
async def find_similar_prompts(
    prompt: str = Query(..., description="Prompt para buscar similares"),
    limit: int = Query(5, ge=1, le=20, description="Número máximo de resultados")
):

    try:
        if len(prompts_storage) == 0:
            return {
                "query": prompt,
                "similar_prompts": [],
                "message": "No hay prompts almacenados para comparar"
            }
        
        if index is None:
            update_faiss_index()
        
        if index is None:
            raise HTTPException(status_code=500, detail="Error inicializando índice de búsqueda")
        
        query_vector = vectorizer.transform([prompt]).toarray().astype('float32')
        faiss.normalize_L2(query_vector)
        
        k = min(limit, len(prompts_storage))
        similarities, indices = index.search(query_vector, k)
        
        similar_prompts = []
        for i, (similarity, idx) in enumerate(zip(similarities[0], indices[0])):
            if idx < len(prompts_storage):  # Verificar índice válido
                similar_prompt = prompts_storage[idx].copy()
                similar_prompt["similarity_score"] = float(similarity)
                similar_prompts.append(similar_prompt)
        
        similar_prompts.sort(key=lambda x: x["similarity_score"], reverse=True)
        
        return {
            "query": prompt,
            "similar_prompts": similar_prompts,
            "total_found": len(similar_prompts)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error buscando prompts similares: {str(e)}")

#GET (adicinal) a /prompts
@app.get("/prompts")
async def get_all_prompts():

    return {
        "prompts": prompts_storage,
        "total": len(prompts_storage)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)