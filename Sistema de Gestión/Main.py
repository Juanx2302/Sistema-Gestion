
from Clases import Libro, Usuario, Biblioteca
from Funciones import mostrar_menu, seleccionar_usuario, seleccionar_libro
 
 
def main():
    biblioteca = Biblioteca()
 
    while True:
        mostrar_menu()
        opcion = input("Ingrese una opción: ").strip()
 
        if opcion == "1":
            titulo = input("Ingrese título del libro: ").strip()
            autor = input("Ingrese autor del libro: ").strip()
            libro = Libro(titulo, autor)
            biblioteca.registrar_libro(libro)
 
        elif opcion == "2":
            nombre = input("Ingrese nombre del usuario: ").strip()
            id_usuario = input("Ingrese ID del usuario: ").strip()
            usuario = Usuario(nombre, id_usuario)
            biblioteca.registrar_usuario(usuario)
 
        elif opcion == "3":
            usuario = seleccionar_usuario(biblioteca)
            if usuario:
                libro = seleccionar_libro(biblioteca)
                if libro:
                    biblioteca.prestar_libro(usuario, libro)
 
        elif opcion == "4":
            usuario = seleccionar_usuario(biblioteca)
            if usuario:
                libro = seleccionar_libro(biblioteca)
                if libro:
                    biblioteca.devolver_libro(usuario, libro)
 
        elif opcion == "5":
            biblioteca.mostrar_estado_libros()
 
        elif opcion == "6":
            print("Fin del programa. ¡Hasta luego!")
            break
 
        else:
            print("Opción inválida. Intente nuevamente.")
 
 
if __name__ == "__main__":
    main()