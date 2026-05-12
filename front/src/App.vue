<template>
  <div class="main-container">
    <header>
      <h1>📦 Sistema de Inventario</h1>
    </header>

    <div class="content">

      <!-- FORMULARIO -->
      <section class="card form-section">
        <h2>Alta de Producto</h2>

        <form @submit.prevent="guardarProducto">
          <div class="form-group">
            <input v-model="nuevoProducto.nombre" type="text" placeholder="Nombre del producto" required />
            <input v-model="nuevoProducto.categoria" type="text" placeholder="Categoría" required />
          </div>

          <div class="form-group">
            <input v-model.number="nuevoProducto.precio" type="number" step="0.01" placeholder="Precio ($)" required />
            <input v-model.number="nuevoProducto.stock" type="number" placeholder="Stock inicial" required />
          </div>

          <button type="submit" class="btn-save">
            Guardar Producto
          </button>
        </form>
      </section>

      <!-- TABLA -->
      <section class="card table-section">
        <h2>Productos en Existencia</h2>

        <div v-if="cargando" class="loader">
          Cargando inventario...
        </div>

        <table v-else>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Categoría</th>
              <th>Precio</th>
              <th>Stock</th>
              <th>Acciones</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="item in productos" :key="item._id">
              <td>{{ item.nombre }}</td>

              <td>
                <span class="badge">{{ item.categoria }}</span>
              </td>

              <td class="price">${{ item.precio }}</td>

              <td>
                <span :class="['stock-tag', item.stock < 5 ? 'low-stock' : '']">
                  {{ item.stock }} pzs
                </span>
              </td>

              <td class="actions">
                <button @click="abrirModalEditar(item)" class="btn-edit">
                  Modificar
                </button>

                <button @click="eliminarProducto(item._id)" class="btn-delete">
                  Eliminar
                </button>
              </td>
            </tr>

            <tr v-if="productos.length === 0 && !cargando">
              <td colspan="5" class="empty-msg">
                No hay productos registrados.
              </td>
            </tr>
          </tbody>
        </table>
      </section>

    </div>

    <!-- MODAL MODIFICAR -->
    <div v-if="modalEditar" class="modal-overlay">
      <div class="modal">
        <h2>Modificar Producto</h2>

        <form @submit.prevent="modificarProducto">
          <input v-model="productoEditar.nombre" type="text" placeholder="Nombre del producto" required/>

          <input v-model="productoEditar.categoria" type="text" placeholder="Categoría" required />

          <input v-model.number="productoEditar.precio" type="number" step="0.01" placeholder="Precio" required />

          <input v-model.number="productoEditar.stock" type="number" placeholder="Stock" required />

          <div class="modal-actions">
            <button type="button" @click="cerrarModalEditar" class="btn-cancel">
              Cancelar
            </button>

            <button type="submit" class="btn-save">
              Guardar Cambios
            </button>
          </div>
        </form>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const productos = ref([])
const cargando = ref(false)
const modalEditar = ref(false)

const nuevoProducto = ref({
  nombre: '',
  precio: null,
  stock: null,
  categoria: ''
})

const productoEditar = ref({
  _id: '',
  nombre: '',
  precio: null,
  stock: null,
  categoria: ''
})

const API_URL = "http://127.0.0.1:8000/api"

// Obtener productos
const obtenerProductos = async () => {
  cargando.value = true

  try {
    const res = await axios.get(`${API_URL}/consultarProductos`)
    productos.value = res.data.data
  } catch (e) {
    console.error("Error al obtener productos:", e)
    alert("No se pudo conectar con el servidor. Verifica que FastAPI esté corriendo.")
  } finally {
    cargando.value = false
  }
}

// Guardar producto
const guardarProducto = async () => {
  try {
    if (
      !nuevoProducto.value.nombre ||
      nuevoProducto.value.precio === null ||
      nuevoProducto.value.stock === null ||
      !nuevoProducto.value.categoria
    ) {
      alert("Por favor, llena todos los campos obligatorios.")
      return
    }

    await axios.post(`${API_URL}/CrearProducto`, nuevoProducto.value)

    nuevoProducto.value = {
      nombre: '',
      precio: null,
      stock: null,
      categoria: ''
    }

    await obtenerProductos()

    alert("¡Producto registrado en Atlas!")
  } catch (e) {
    console.error("Error al guardar:", e)
    alert("Error al guardar el producto.")
  }
}

// Abrir modal
const abrirModalEditar = (item) => {
  productoEditar.value = {
    _id: item._id,
    nombre: item.nombre,
    precio: item.precio,
    stock: item.stock,
    categoria: item.categoria
  }

  modalEditar.value = true
}

// Cerrar modal
const cerrarModalEditar = () => {
  modalEditar.value = false

  productoEditar.value = {
    _id: '',
    nombre: '',
    precio: null,
    stock: null,
    categoria: ''
  }
}

const modificarProducto = async () => {
  try {
    if (
      !productoEditar.value.nombre ||
      productoEditar.value.precio === null ||
      productoEditar.value.stock === null ||
      !productoEditar.value.categoria
    ) {
      alert("Por favor, llena todos los campos.")
      return
    }

    await axios.put(
      `${API_URL}/EditarProducto/${productoEditar.value._id}`,
      {
        nombre: productoEditar.value.nombre,
        precio: productoEditar.value.precio,
        stock: productoEditar.value.stock,
        categoria: productoEditar.value.categoria
      }
    )

    cerrarModalEditar()
    await obtenerProductos()

    alert("Producto modificado correctamente.")
  } catch (e) {
    console.error("Error al modificar:", e)
    alert("Error al modificar el producto.")
  }
}

// Eliminar producto
const eliminarProducto = async (id) => {
  if (confirm("¿Estás seguro de eliminar este producto?")) {
    try {
      await axios.delete(`${API_URL}/EliminarProducto/${id}`)
      await obtenerProductos()
    } catch (e) {
      console.error("Error al eliminar:", e)
      alert("Error al eliminar el producto.")
    }
  }
}

onMounted(() => {
  obtenerProductos()
})
</script>

<style scoped>
.main-container {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background-color: #f4f7f6;
  min-height: 100vh;
  padding: 2rem;
  color: #333;
}

header {
  text-align: center;
  margin-bottom: 2rem;
}

header h1 {
  color: #2c3e50;
  margin-bottom: 0.5rem;
}

header p {
  color: #7f8c8d;
}

.content {
  max-width: 900px;
  margin: 0 auto;
}

.card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  margin-bottom: 2rem;
}

h2 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  font-size: 1.2rem;
  color: #34495e;
  border-bottom: 2px solid #eee;
  padding-bottom: 0.5rem;
}

.form-group {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
}

input {
  flex: 1;
  width: 100%;
  padding: 0.8rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  box-sizing: border-box;
}

input:focus {
  outline: none;
  border-color: #3498db;
}

.btn-save {
  width: 100%;
  padding: 1rem;
  background-color: #27ae60;
  color: white;
  border: none;
  border-radius: 6px;
  font-weight: bold;
  cursor: pointer;
  transition: background 0.3s;
}

.btn-save:hover {
  background-color: #219150;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}

th {
  text-align: left;
  background: #f8f9fa;
  padding: 1rem;
  color: #7f8c8d;
  text-transform: uppercase;
  font-size: 0.8rem;
}

td {
  padding: 1rem;
  border-bottom: 1px solid #eee;
}

.price {
  font-weight: bold;
  color: #2c3e50;
}

.badge {
  background: #ebf5fb;
  color: #3498db;
  padding: 0.2rem 0.6rem;
  border-radius: 20px;
  font-size: 0.85rem;
}

.stock-tag {
  font-weight: bold;
}

.low-stock {
  color: #e74c3c;
  animation: blink 1.5s infinite;
}

.actions {
  display: flex;
  gap: 0.5rem;
}

.btn-edit {
  background: #3498db;
  border: none;
  color: white;
  cursor: pointer;
  font-weight: bold;
  padding: 0.5rem 0.8rem;
  border-radius: 6px;
}

.btn-edit:hover {
  background: #217dbb;
}

.btn-delete {
  background: #e74c3c;
  border: none;
  color: white;
  cursor: pointer;
  font-weight: bold;
  padding: 0.5rem 0.8rem;
  border-radius: 6px;
}

.btn-delete:hover {
  background: #c0392b;
}

.empty-msg {
  text-align: center;
  padding: 2rem;
  color: #95a5a6;
  font-style: italic;
}

.loader {
  text-align: center;
  padding: 2rem;
  color: #3498db;
  font-weight: bold;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(44, 62, 80, 0.65);
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 1rem;
  box-sizing: border-box;
  z-index: 999;
}

.modal {
  background: white;
  width: 100%;
  max-width: 450px;
  padding: 2rem;
  border-radius: 14px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
}

.modal form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
}

.btn-cancel {
  width: 100%;
  padding: 1rem;
  background-color: #95a5a6;
  color: white;
  border: none;
  border-radius: 6px;
  font-weight: bold;
  cursor: pointer;
}

.btn-cancel:hover {
  background-color: #7f8c8d;
}

@keyframes blink {
  50% {
    opacity: 0.5;
  }
}
</style>