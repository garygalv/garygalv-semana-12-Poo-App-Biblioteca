class Libro:
    """
    Clase que representa un libro en la biblioteca digital.
    - Título y autor se almacenan como tupla (inmutable) para cumplir requisito.
    - ISBN es único y sirve como clave en el diccionario del servicio.
    - Se encapsulan los atributos con _ (protected).
    """
    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        self._titulo_autor = (titulo.strip(), autor.strip())  # Tupla inmutable
        self._categoria = categoria.strip()
        self._isbn = isbn.strip()

    # Getters (propiedades para acceso controlado)
    @property
    def titulo(self):
        return self._titulo_autor[0]

    @property
    def autor(self):
        return self._titulo_autor[1]

    @property
    def categoria(self):
        return self._categoria

    @property
    def isbn(self):
        return self._isbn

    def __str__(self):
        return f"ISBN: {self._isbn} | \"{self.titulo}\" - {self.autor} ({self.categoria})"

    def __repr__(self):
        return f"Libro({self.titulo!r}, {self.autor!r}, {self.categoria!r}, {self._isbn!r})"