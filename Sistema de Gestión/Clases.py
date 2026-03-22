
class Libro:
    def __init__(self, titulo: str, autor: str):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True
 
    def prestar(self):
        if self.disponible:
            self.disponible = False
        else:
            print("El libro no está disponible.")
 
    def devolver(self):
        self.disponible = True
 
    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f'"{self.titulo}" de {self.autor} - {estado}'
 
 
class Usuario:
    def __init__(self, nombre: str, id_usuario: str):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados: list[Libro] = []
 
    def agregar_libro(self, libro: Libro):
        self.libros_prestados.append(libro)
 
    def devolver_libro(self, libro: Libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
 
    def __str__(self):
        return f"{self.nombre} (ID: {self.id_usuario})"
 
 
class Biblioteca:
    def __init__(self):
        self.libros: list[Libro] = []
        self.usuarios: list[Usuario] = []
 
    def registrar_libro(self, libro: Libro):
        self.libros.append(libro)
        print(f'Libro "{libro.titulo}" registrado correctamente.')
 
    def registrar_usuario(self, usuario: Usuario):
        self.usuarios.append(usuario)
        print(f'Usuario "{usuario.nombre}" registrado correctamente.')
 
    def prestar_libro(self, usuario: Usuario, libro: Libro):
        if libro.disponible:
            libro.prestar()
            usuario.agregar_libro(libro)
            print(f'Préstamo realizado: "{libro.titulo}" → {usuario.nombre}.')
        else:
            print(f'El libro "{libro.titulo}" no está disponible.')
 
    def devolver_libro(self, usuario: Usuario, libro: Libro):
        libro.devolver()
        usuario.devolver_libro(libro)
        print(f'Devolución realizada: "{libro.titulo}" devuelto por {usuario.nombre}.')
 
    def mostrar_estado_libros(self):
        if not self.libros:
            print("No hay libros registrados.")
            return
        print("\n--- Estado de libros ---")
        for libro in self.libros:
            print(f"  {libro}")
        print()

    
