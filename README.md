# Microservicio LLM - Entrevista Técnica Full-Stack Python

Microservicio con FastAPI que procesa prompts con LLM simulado y búsqueda de similitud usando FAISS.

## 🎯 Reto Técnico Implementado

- **POST /prompt**: Procesa prompts con LLM simulado y los almacena
- **GET /similar**: Encuentra prompts similares usando FAISS
- **Función LLM simulada**: Invierte el string con delay de 1 segundo
- **Dockerizado**: Listo para ejecutar en local

## 🚀 Ejecutar la aplicación

```bash
# Navegar al directorio del proyecto
cd fastapi_docker_post_api

# Ejecutar con Docker Compose
docker-compose up --build
```

## 🌐 Acceso

- **API**: http://localhost:8000
- **Documentación Swagger**: http://localhost:8000/docs
- **Documentación ReDoc**: http://localhost:8000/redoc

## 📝 Endpoints

### POST /prompt
Procesa un prompt con LLM simulado y lo guarda
```json
{
  "prompt": "¿Cuál es la capital de Francia?"
}
```

**Respuesta:**
```json
{
  "id": 1,
  "prompt": "¿Cuál es la capital de Francia?",
  "response": "[LLM_RESPONSE] ?aicnarF ed latipac al se láuC¿",
  "timestamp": "2025-08-02T05:30:15.123456"
}
```

### GET /similar
Encuentra prompts similares usando FAISS
```
GET /similar?prompt=¿Cuál es la capital de España?&limit=5
```

**Respuesta:**
```json
{
  "query": "¿Cuál es la capital de España?",
  "similar_prompts": [
    {
      "id": 1,
      "prompt": "¿Cuál es la capital de Francia?",
      "response": "[LLM_RESPONSE] ?aicnarF ed latipac al se láuC¿",
      "timestamp": "2025-08-02T05:30:15.123456",
      "similarity_score": 0.892
    }
  ],
  "total_found": 1
}
```

## 🧪 Probar la API

```bash
# Procesar un prompt
curl -X POST "http://localhost:8000/prompt" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "¿Cuál es la capital de Francia?"}'

# Buscar prompts similares
curl "http://localhost:8000/similar?prompt=¿Cuál es la capital de España?&limit=3"

# Ver todos los prompts (endpoint adicional)
curl http://localhost:8000/prompts

# Ejecutar script de pruebas completo
python test_api.py
```

## 🔧 Tecnologías Utilizadas

- **FastAPI**: Framework para APIs
- **FAISS**: Búsqueda de similitud vectorial
- **scikit-learn**: TF-IDF vectorization
- **Docker**: Containerización
- **Pydantic**: Validación de datos

## 🚀 Otras opciones de ejecución

### Sin Docker
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

### Producción
```bash
docker-compose -f docker-compose.prod.yml up --build -d
```