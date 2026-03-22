from Clases import Biblioteca
 
 
def mostrar_menu():
    print("\n========== MENÚ BIBLIOTECA ==========")
    print("  1. Registrar libro")
    print("  2. Registrar usuario")
    print("  3. Prestar libro")
    print("  4. Devolver libro")
    print("  5. Ver estado de libros")
    print("  6. Salir")
    print("=====================================")
 
 
def seleccionar_usuario(biblioteca: Biblioteca):
    if not biblioteca.usuarios:
        print("No hay usuarios registrados.")
        return None
    print("\nUsuarios disponibles:")
    for i, u in enumerate(biblioteca.usuarios, 1):
        print(f"  {i}. {u}")
    try:
        idx = int(input("Seleccione número de usuario: ")) - 1
        if 0 <= idx < len(biblioteca.usuarios):
            return biblioteca.usuarios[idx]
        print("Selección inválida.")
    except ValueError:
        print("Ingrese un número válido.")
    return None
 
 
def seleccionar_libro(biblioteca: Biblioteca):
    if not biblioteca.libros:
        print("No hay libros registrados.")
        return None
    print("\nLibros disponibles:")
    for i, l in enumerate(biblioteca.libros, 1):
        print(f"  {i}. {l}")
    try:
        idx = int(input("Seleccione número de libro: ")) - 1
        if 0 <= idx < len(biblioteca.libros):
            return biblioteca.libros[idx]
        print("Selección inválida.")
    except ValueError:
        print("Ingrese un número válido.")
    return None
 