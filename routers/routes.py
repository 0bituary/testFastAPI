from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from app.database import get_session
from app.models.rrhh import Empleado, Nomina

router = APIRouter(prefix="/rrhh", tags=["Recursos Humanos"])

# Create - Crear registro mediante POST [cite: 17]
@router.post("/empleados/", response_model=Empleado)
def crear_empleado(empleado: Empleado, session: Session = Depends(get_session)):
    session.add(empleado)
    session.commit()
    session.refresh(empleado)
    return empleado

# Read - Consultar todos los registros [cite: 17]
@router.get("/empleados/", response_model=List[Empleado])
def listar_empleados(session: Session = Depends(get_session)):
    return session.exec(select(Empleado)).all()

# Lógica Ampliada - Búsqueda por documento [cite: 18, 19]
@router.get("/empleados/buscar/{documento}", response_model=Empleado)
def buscar_por_dni(documento: str, session: Session = Depends(get_session)):
    statement = select(Empleado).where(Empleado.documento == documento)
    resultado = session.exec(statement).first()
    if not resultado:
        # Manejo de errores con HTTPException [cite: 24]
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return resultado

# Delete - Eliminación lógica o física [cite: 17]
@router.delete("/empleados/{empleado_id}")
def eliminar_empleado(empleado_id: int, session: Session = Depends(get_session)):
    db_empleado = session.get(Empleado, empleado_id)
    if not db_empleado:
        raise HTTPException(status_code=404, detail="Registro inexistente")
    session.delete(db_empleado)
    session.commit()
    return {"ok": True}