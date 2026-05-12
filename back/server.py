from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from bd import db
from bson import ObjectId

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"mensaje": "Servidor funcionando"}

@app.post("/api/CrearProducto")
def crear_producto(producto: dict): # Cambié el nombre a 'producto' para que sea más claro
    coleccion = db["productos"]

    # 1. El método correcto es insert_one (faltaba la 't')
    resultado = coleccion.insert_one(producto)

    return {
        "mensaje": "insertado correctamente",
        # 2. El atributo correcto es inserted_id (en pasado y con 'ed')
        "id_insertado": str(resultado.inserted_id)
    }

@app.get("/api/consultarProductos")
def consultar_producto(): # Quitamos el (producto: dict) porque es un GET
    # Definimos la colección
    coleccion = db["productos"]
    
    # Obtenemos los datos y los convertimos a una lista
    # Usamos un bucle rápido para convertir el _id en texto y que no de error
    resultados = list(coleccion.find())
    
    for p in resultados:
        p["_id"] = str(p["_id"])
    
    return {
        "mensaje": "productos consultados correctamente",
        "data": resultados  # <--- ¡Importante devolver los datos!
    }



@app.delete("/api/EliminarProducto/{id_producto}")
def eliminar_producto(id_producto: str):
    try:
        coleccion = db["productos"]
        
        # Usamos delete_one y convertimos el string que viene de la URL a un ObjectId real
        resultado = coleccion.delete_one({"_id": ObjectId(id_producto)})
        
        # Verificamos si realmente se borró algo
        if resultado.deleted_count == 1:
            return {"mensaje": f"Producto con ID {id_producto} eliminado correctamente"}
        else:
            return {"mensaje": "No se encontró ningún producto con ese ID", "status": 404}
            
    except Exception as e:
        return {"error": "El ID proporcionado no tiene un formato válido o hubo un error", "detalle": str(e)}




@app.put("/api/EditarProducto/{id_producto}")
def editar_producto(id_producto: str, nuevos_datos: dict):
    try:
        coleccion = db["productos"]
        
        # Usamos update_one
        # El primer diccionario es el filtro (¿A quién editamos?)
        # El segundo es la actualización (¿Qué cambiamos?) usando el operador "$set"
        resultado = coleccion.update_one(
            {"_id": ObjectId(id_producto)}, 
            {"$set": nuevos_datos}
        )
        
        if resultado.matched_count == 1:
            return {
                "mensaje": f"Producto {id_producto} actualizado correctamente",
                "cambios_realizados": resultado.modified_count
            }
        else:
            return {"mensaje": "No se encontró el producto para editar", "status": 404}
            
    except Exception as e:
        return {"error": "Error al actualizar", "detalle": str(e)}