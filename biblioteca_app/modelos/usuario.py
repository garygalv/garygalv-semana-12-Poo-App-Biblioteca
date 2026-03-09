class Usuario:
    """
    Clase que representa un usuario de la biblioteca.
    - Tiene lista de libros prestados (puede estar vacía).
    - ID único (controlado desde el servicio).
    """
    def __init__(self, nombre: str, id_usuario: str):
        self._nombre = nombre.strip()
        self._id_usuario = id_usuario.strip()
        self._libros_prestados = []  # Lista de objetos Libro

    @property
    def nombre(self):
        return self._nombre

    @property
    def id_usuario(self):
        return self._id_usuario

    @property
    def libros_prestados(self):
        return self._libros_prestados[:]  # Copia para no modificar directamente

    def prestar_libro(self, libro):
        """Método interno para que el servicio lo use."""
        self._libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        """Devuelve True si se pudo devolver, False si no lo tenía."""
        for i, libro in enumerate(self._libros_prestados):
            if libro.isbn == isbn:
                del self._libros_prestados[i]
                return True
        return False

    def tiene_libro(self, isbn: str) -> bool:
        return any(libro.isbn == isbn for libro in self._libros_prestados)

    def __str__(self):
        return f"Usuario: {self._nombre} (ID: {self._id_usuario}) - Prestados: {len(self._libros_prestados)}"