import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_llm_microservice():
    """
    Script de prueba para el microservicio LLM
    """
    print("🧪 Iniciando pruebas del microservicio LLM...")
    
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"✅ API funcionando - Status: {response.status_code}")
        print(f"   Respuesta: {response.json()}")
    except Exception as e:
        print(f"❌ Error conectando a la API: {e}")
        return
    
    test_prompts = [
        "¿Cuál es la capital de Francia?",
        "Explica qué es machine learning",
        "Escribe un poema sobre el mar",
        "¿Cómo funciona la inteligencia artificial?",
        "Cuéntame sobre la historia de Python"
    ]
    
    print(f"\n📝 Procesando {len(test_prompts)} prompts...")
    
    for i, prompt in enumerate(test_prompts, 1):
        try:
            print(f"\n🔄 Procesando prompt {i}: '{prompt[:50]}...'")
            
            start_time = time.time()
            response = requests.post(f"{BASE_URL}/prompt", json={"prompt": prompt})
            end_time = time.time()
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Prompt procesado en {end_time - start_time:.2f}s")
                print(f"   ID: {result['id']}")
                print(f"   Respuesta LLM: {result['response'][:100]}...")
            else:
                print(f"❌ Error procesando prompt - Status: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error procesando prompt: {e}")
    
    print(f"\n🔍 Probando búsqueda de similitud...")
    
    similarity_queries = [
        "¿Cuál es la capital de España?",
        "¿Qué es deep learning?",
        "Poema sobre el océano"
    ]
    
    for query in similarity_queries:
        try:
            print(f"\n🔎 Buscando similares para: '{query}'")
            response = requests.get(f"{BASE_URL}/similar", params={"prompt": query, "limit": 3})
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Encontrados {result['total_found']} prompts similares")
                
                for similar in result['similar_prompts']:
                    print(f"   📌 ID {similar['id']} (Score: {similar['similarity_score']:.3f})")
                    print(f"      Prompt: {similar['prompt'][:60]}...")
            else:
                print(f"❌ Error buscando similares - Status: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error buscando similares: {e}")
    
    # Test endpoint adicional
    try:
        response = requests.get(f"{BASE_URL}/prompts")
        if response.status_code == 200:
            prompts = response.json()
            print(f"\n📊 Total de prompts almacenados: {prompts['total']}")
        else:
            print(f"❌ Error obteniendo prompts - Status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error obteniendo prompts: {e}")
    
    print("\n🎉 Pruebas del microservicio LLM completadas!")
    print("\n📋 Resumen de endpoints probados:")
    print("   ✅ GET /")
    print("   ✅ POST /prompt") 
    print("   ✅ GET /similar")
    print("   ✅ GET /prompts")

if __name__ == "__main__":
    test_llm_microservice()