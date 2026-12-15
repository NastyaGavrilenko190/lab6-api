from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Transport Route API", version="1.0.0")

# Модель данных (DTO) согласно UML
class RouteBase(BaseModel):
    id: int
    name: str
    length_km: float
    is_active: bool

# Хранилище в памяти (In-Memory)
routes_db = [
    RouteBase(id=1, name="Маршрут №1", length_km=15.5, is_active=True),
    RouteBase(id=2, name="Маршрут №42", length_km=22.0, is_active=False)
]

@app.get("/api/v1/routes/", response_model=List[RouteBase], status_code=200)
def get_routes():
    return routes_db

@app.get("/api/v1/routes/{route_id}", response_model=RouteBase, status_code=200)
def get_route(route_id: int):
    route = next((r for r in routes_db if r.id == route_id), None)
    if not route:
        raise HTTPException(status_code=404, detail="Маршрут не найден")
    return route

@app.post("/api/v1/routes/", response_model=RouteBase, status_code=201)
def create_route(route: RouteBase):
    routes_db.append(route)
    return route

@app.delete("/api/v1/routes/{route_id}", status_code=200)
def delete_route(route_id: int):
    global routes_db
    routes_db = [r for r in routes_db if r.id != route_id]
    return {"message": "Маршрут успешно удален"}