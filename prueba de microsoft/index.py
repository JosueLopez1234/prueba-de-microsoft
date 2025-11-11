from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import List, Optional
import uvicorn

app = FastAPI(title="API de Gestión de Eventos", version="1.0.0")

# ============= MODELOS =============
class EventoCreate(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=200)
    fecha_inicio: datetime
    fecha_fin: datetime
    cupo: int = Field(..., ge=0)
    
    @field_validator('fecha_fin')
    def validar_fechas(cls, fecha_fin, info):
        fecha_inicio = info.data.get('fecha_inicio')
        if fecha_inicio and fecha_fin < fecha_inicio:
            raise ValueError('fecha_fin debe ser mayor o igual a fecha_inicio')
        return fecha_fin

class EventoResponse(BaseModel):
    id: int
    titulo: str
    fecha_inicio: datetime
    fecha_fin: datetime
    cupo: int
    inscritos_count: int

class RegistroRequest(BaseModel):
    email: EmailStr

class RegistroResponse(BaseModel):
    evento_id: int
    usuario_email: str
    mensaje: str

class ErrorResponse(BaseModel):
    status: str
    message: str

# ============= ALMACENAMIENTO EN MEMORIA =============
eventos_db = {}
inscripciones_db = []
contador_eventos = 0

# ============= ENDPOINTS =============

@app.get("/events", response_model=List[EventoResponse], tags=["Eventos"])
def listar_eventos():
    """
    Lista todos los eventos disponibles.
    """
    eventos = []
    for evento_id, evento in eventos_db.items():
        # Contar inscripciones
        inscritos = len([i for i in inscripciones_db if i['evento_id'] == evento_id])
        eventos.append(EventoResponse(
            id=evento_id,
            titulo=evento['titulo'],
            fecha_inicio=evento['fecha_inicio'],
            fecha_fin=evento['fecha_fin'],
            cupo=evento['cupo'],
            inscritos_count=inscritos
        ))
    return eventos


@app.post("/events", response_model=EventoResponse, status_code=status.HTTP_201_CREATED, tags=["Eventos"])
def crear_evento(evento: EventoCreate):
    """
    Crea un nuevo evento con validaciones.
    
    Validaciones:
    - titulo: obligatorio, máximo 200 caracteres
    - fecha_fin >= fecha_inicio
    - cupo >= 0
    """
    global contador_eventos
    contador_eventos += 1
    
    evento_data = {
        'titulo': evento.titulo,
        'fecha_inicio': evento.fecha_inicio,
        'fecha_fin': evento.fecha_fin,
        'cupo': evento.cupo
    }
    
    eventos_db[contador_eventos] = evento_data
    
    return EventoResponse(
        id=contador_eventos,
        titulo=evento.titulo,
        fecha_inicio=evento.fecha_inicio,
        fecha_fin=evento.fecha_fin,
        cupo=evento.cupo,
        inscritos_count=0
    )


@app.post("/events/{evento_id}/register", response_model=RegistroResponse, tags=["Inscripciones"])
def registrar_usuario(evento_id: int, registro: RegistroRequest):
    """
    Inscribe un usuario a un evento por email.
    
    Validaciones:
    - El evento debe existir
    - No se permite inscribir si el cupo está completo
    - No se permiten inscripciones duplicadas
    """
    # Verificar si el evento existe
    if evento_id not in eventos_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "status": "error",
                "message": f"Evento con id {evento_id} no encontrado"
            }
        )
    
    evento = eventos_db[evento_id]
    
    # Verificar inscripción duplicada
    for inscripcion in inscripciones_db:
        if inscripcion['evento_id'] == evento_id and inscripcion['usuario_email'] == registro.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={
                    "status": "error",
                    "message": f"El usuario {registro.email} ya está inscrito en este evento"
                }
            )
    
    # Verificar cupo disponible
    inscritos_actuales = len([i for i in inscripciones_db if i['evento_id'] == evento_id])
    if inscritos_actuales >= evento['cupo']:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "status": "error",
                "message": "No hay cupo disponible para este evento"
            }
        )
    
    # Crear inscripción
    nueva_inscripcion = {
        'evento_id': evento_id,
        'usuario_email': registro.email
    }
    inscripciones_db.append(nueva_inscripcion)
    
    return RegistroResponse(
        evento_id=evento_id,
        usuario_email=registro.email,
        mensaje=f"Usuario {registro.email} inscrito exitosamente en el evento '{evento['titulo']}'"
    )


@app.get("/", tags=["Información"])
def root():
    """Endpoint de bienvenida con información de la API"""
    return {
        "mensaje": "API de Gestión de Eventos - Comunidad Microsoft",
        "version": "1.0.0",
        "endpoints": {
            "GET /events": "Lista todos los eventos",
            "POST /events": "Crea un nuevo evento",
            "POST /events/{id}/register": "Inscribe un usuario a un evento"
        },
        "documentacion": "/docs"
    }


# ============= EJECUCIÓN =============
if __name__ == "__main__":
    print(" Iniciando API de Gestión de Eventos...")
    print(" Documentación interactiva: http://localhost:8000/docs")
    print(" Documentación alternativa: http://localhost:8000/redoc")
    uvicorn.run(app, host="0.0.0.0", port=8000)