from modelos.libro import Libro
from modelos.usuario import Usuario

class BibliotecaServicio:
    """
    Capa de servicios: contiene TODA la lógica de negocio.
    - libros: dict[ISBN -> Libro]
    - usuarios: dict[ID -> Usuario]
    - ids_usuarios: set de IDs para garantizar unicidad rápidamente
    """
    def __init__(self):
        self._libros = {}          # ISBN -> Libro
        self._usuarios = {}        # ID -> Usuario
        self._ids_usuarios = set() # Para chequeo rápido de IDs únicos

    # --- Gestión de libros ---
    def agregar_libro(self, titulo: str, autor: str, categoria: str, isbn: str) -> str:
        if isbn in self._libros:
            return f"Error: Ya existe un libro con ISBN {isbn}"
        libro = Libro(titulo, autor, categoria, isbn)
        self._libros[isbn] = libro
        return f"Libro agregado: {libro}"

    def quitar_libro(self, isbn: str) -> str:
        if isbn not in self._libros:
            return f"Error: No existe libro con ISBN {isbn}"
        # Verificar que no esté prestado
        for usuario in self._usuarios.values():
            if usuario.tiene_libro(isbn):
                return f"Error: El libro {isbn} está prestado a {usuario.nombre}"
        del self._libros[isbn]
        return f"Libro con ISBN {isbn} eliminado correctamente"

    # --- Gestión de usuarios ---
    def registrar_usuario(self, nombre: str, id_usuario: str) -> str:
        if id_usuario in self._ids_usuarios:
            return f"Error: Ya existe usuario con ID {id_usuario}"
        usuario = Usuario(nombre, id_usuario)
        self._usuarios[id_usuario] = usuario
        self._ids_usuarios.add(id_usuario)
        return f"Usuario registrado: {usuario}"

    def dar_baja_usuario(self, id_usuario: str) -> str:
        if id_usuario not in self._usuarios:
            return f"Error: No existe usuario con ID {id_usuario}"
        if self._usuarios[id_usuario].libros_prestados:
            return f"Error: El usuario {id_usuario} tiene libros prestados. Deben devolverse primero."
        del self._usuarios[id_usuario]
        self._ids_usuarios.remove(id_usuario)
        return f"Usuario {id_usuario} dado de baja correctamente"

    # --- Préstamos y devoluciones ---
    def prestar_libro(self, id_usuario: str, isbn: str) -> str:
        if id_usuario not in self._usuarios:
            return f"Error: Usuario {id_usuario} no registrado"
        if isbn not in self._libros:
            return f"Error: Libro {isbn} no existe"
        usuario = self._usuarios[id_usuario]
        if usuario.tiene_libro(isbn):
            return f"Error: El usuario ya tiene prestado el libro {isbn}"
        libro = self._libros[isbn]
        usuario.prestar_libro(libro)
        return f"Libro '{libro.titulo}' prestado a {usuario.nombre}"

    def devolver_libro(self, id_usuario: str, isbn: str) -> str:
        if id_usuario not in self._usuarios:
            return f"Error: Usuario {id_usuario} no registrado"
        usuario = self._usuarios[id_usuario]
        if usuario.devolver_libro(isbn):
            return f"Libro {isbn} devuelto por {usuario.nombre}"
        return f"Error: El usuario {id_usuario} no tenía prestado el libro {isbn}"

    # --- Búsquedas ---
    def buscar_por_titulo(self, texto: str):
        texto = texto.lower()
        return [libro for libro in self._libros.values() if texto in libro.titulo.lower()]

    def buscar_por_autor(self, texto: str):
        texto = texto.lower()
        return [libro for libro in self._libros.values() if texto in libro.autor.lower()]

    def buscar_por_categoria(self, categoria: str):
        categoria = categoria.lower()
        return [libro for libro in self._libros.values() if categoria == libro.categoria.lower()]

    # --- Listado ---
    def listar_prestados_usuario(self, id_usuario: str):
        if id_usuario not in self._usuarios:
            return None
        return self._usuarios[id_usuario].libros_prestados

    def listar_todos_libros(self):
        return list(self._libros.values())