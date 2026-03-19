# Omni Logistic Connect

Omni Logistic Connect es un MVP en Python para centralizar dos flujos logísticos:

- Consulta unificada de tracking de envios.
- Orquestacion de despachos entre servicios internos.

El proyecto combina una API en FastAPI con una interfaz web ligera en Flask para demostrar los flujos principales del sistema.

## Funcionalidades

- Endpoint de tracking unificado: `GET /tracking/{shipment_id}`
- Endpoint de despacho: `POST /dispatch`
- UI web para consultar tracking y registrar despachos
- Integracion simulada con un sistema legacy REST
- Publicacion y consumo basicos mediante un broker de integracion
- Coordinacion de inventario, flota y seguro mediante el patron Mediator

## Arquitectura

El proyecto implementa varios patrones de integracion y desacoplamiento:

- `Bridge`: adapta el sistema legacy REST a un modelo de dominio consistente.
- `Mediator`: coordina validaciones de inventario, flota y seguro durante el despacho.
- `Broker`: simula intercambio de mensajes para solicitudes y respuestas de tracking.
- `Composition Root`: `app_factory.py` centraliza la construccion de dependencias.

Estructura principal:

```text
broker/       Publicacion y consumo de eventos de integracion
bridges/      Adaptadores hacia sistemas legacy
controllers/  Casos de entrada para tracking y despacho
domain/       Modelos de negocio
mediator/     Coordinacion del flujo de despacho
services/     Servicios de inventario, flota y seguro
templates/    Vistas Flask
static/       Estilos de la UI
tests/        Pruebas automatizadas
```

## Requisitos

- Python 3.10 o superior

## Instalacion

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## Ejecucion

API FastAPI:

```bash
uvicorn main:app --reload
```

UI Flask:

```bash
flask --app flask_ui:app run
```

## Endpoints principales

### Consultar tracking

```http
GET /tracking/SHIP-001
```

Respuesta esperada:

```json
{
  "shipment_id": "SHIP-001",
  "status": "IN_TRANSIT",
  "origin": "Bogota DC",
  "destination": "Medellin Hub",
  "eta": "2026-03-15"
}
```

### Crear despacho

```http
POST /dispatch
Content-Type: application/json
```

```json
{
  "dispatch_id": "DSP-001",
  "shipment_id": "SHIP-001",
  "warehouse_id": "WH-BOG",
  "items": [
    {
      "sku": "SKU-1",
      "quantity": 1
    }
  ]
}
```

Respuesta esperada:

```json
{
  "status": "CONFIRMADO",
  "message": "El despacho DSP-001 fue confirmado correctamente."
}
```

## Pruebas

```bash
pytest -q
```

Cobertura actual validada por pruebas:

- Modelos de dominio
- API FastAPI
- UI Flask
- Broker de integracion
- Mediator de despacho

## Diagramas

El proyecto incluye diagramas UML en:

- `UML-DIAGRAMAS/diagrama-clases-mvp.png`
- `UML-DIAGRAMAS/diagrama-componentes.png`
- `UML-DIAGRAMAS/diagrama-secuencia.png`

## Estado

Este repositorio representa un MVP academico orientado a integracion de sistemas de software y demostracion de patrones de arquitectura.
