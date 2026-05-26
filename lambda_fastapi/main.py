from mangum import Mangum
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
handler=Mangum(app)

class Persona(BaseModel):
    nombre: str
    edad: int
    altura: float

@app.post("/persona")
async def obtener_persona(persona: Persona):
    print(persona.nombre, persona.edad, persona.altura)
    return persona

@app.get("/prueba")
async def obtener_variable(variable:str):
    return {"mensaje":f"{variable}"}

@app.get("/")
async def root():
    return {"mensaje":"Universidad EIA"}


# Guia para desplegar imagen en ECR:
# 1. Logearse con el comando que nos entrega el repositorio creado de ECR, por ejemplo:
# aws ecr get-login-password --region us-east-2 | docker login --username AWS --password-stdin 802655955683.dkr.ecr.us-east-2.amazonaws.com
# 2. Construir la imagen usando el comando:
# docker build --platform linux/amd64 --provenance=false -t so-test-smm:latest .
# Se debe tener cuidado que en lugar de so-test-smm:latest se debe colocar el nombre del repositorio creado en ECR.
# 3. Agregar etiqueta a la imagen usando el comando:
# docker tag so-test-smm:latest 802655955683.dkr.ecr.us-east-2.amazonaws.com/so-test-smm:latest
# 4. Hacer push de la imagen al repositorio usando el comando que obtenemos del repositorio creado en ECR, por ejemplo:
# docker push 802655955683.dkr.ecr.us-east-2.amazonaws.com/so-test-smm:latest