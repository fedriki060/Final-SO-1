(Terminé usando Lambda_FastAPI ya que me mostraba error al descargar el lambda_final)

**Historial de comandos:

- aws ecr get-login-password --region us-east-2 | docker login --username AWS --password-stdin 841162702019.dkr.ecr.us-east-2.amazonaws.com/final-punto1

- docker buildx build --platform linux/amd64 --provenance=false --load -t 841162702019.dkr.ecr.us-east-2.amazonaws.com/final-punto1:latest .

(Proximos dos obtenidos del boton de view push commands en el ECR)
- docker tag final-punto1:latest 841162702019.dkr.ecr.us-east-2.amazonaws.com/final-punto1:latest

- docker push 841162702019.dkr.ecr.us-east-2.amazonaws.com/final-punto1:latest

(En el examen no logre realizar este punto debido a falta de buena conección y por bloqueo del docker por el wifi de la universidad)
