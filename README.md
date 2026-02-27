# TaskFlow API

API REST construida con FastAPI siguiendo una arquitectura de capas y estructuras de datos personalizadas

## Arquitectura

El proyecto sigue un modelo de 4 capas:
1. Controller: Maneja las rutas, validación de entrada y respuestas HTTP
2. Service: Contiene la lógica de negocio y coordina las operaciones
3. Repository: Implementación manual de estructuras de datos en memoria
4. Model: Definición de esquemas de datos usando Pydantic

## Estructuras de Datos Implementadas
- LinkedList (Backlog): Lista enlazada simple para almacenar tareas de fondo
- Stack (Undo): Pila (LIFO) para manejar acciones de deshacer
- Queue (Processing Queue)**: Cola (FIFO) para el procesamiento secuencial de tareas

## Requisitos
- Python 3.8 o version mas reciente
- FastAPI
- Uvicorn

## Instalación

1. Clonar el repositorio o navegar a la carpeta `taskflow`.
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   #Necesario para su ejecucion 
   ```

## Ejecución

Para iniciar el servidor, ejecuta:
```bash o CMD
python -m app.main
```
O usando uvicorn directamente:
```bash
uvicorn app.main:app --reload
```

La API estará disponible en `http://localhost:8000`
Puedes acceder a la documentación interactiva en `http://localhost:8000/docs`

## Endpoints Principales

### Backlog
- `POST /backlog/tasks`: Crear una tarea
- `GET /backlog/tasks`: Listar todas las tareas
- `DELETE /backlog/tasks/{id}`: Eliminar una tarea por ID

### Undo
- `POST /undo`: Agregar una tarea a la pila de deshacer (requiere ID)
- `GET /undo/peek`: Ver la última tarea en la pila
- `DELETE /undo`: Eliminar (pop) la última tarea de la pila

### Queue
- `POST /queue`: Encolar una tarea para procesamiento (requiere ID)
- `GET /queue/next`: Ver la siguiente tarea en la cola
- `DELETE /queue`: Procesar (dequeue) la siguiente tarea

##Comentarios extra
- La API fue hecha con ayuda de Gemini CLI enseñada en clase
- la mayoria de las respuestas al momento de ejecutar alguna accion en la API las dejo en ingles la IA