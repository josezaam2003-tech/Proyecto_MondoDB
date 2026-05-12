import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Cargamos las variables del archivo .env
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

def get_database():
    try:
        # Creamos la conexión
        client = MongoClient(MONGO_URI)
        
        # Seleccionamos la base de datos (reemplaza 'mi_db' por el nombre de tu base)
        db = client['Cluster0']
        print("✅ Conexión exitosa a MongoDB")
        return db
    except Exception as e:
        print(f"❌ Error al conectar a MongoDB: {e}")
        return None

# Instancia única para exportar
db = get_database()