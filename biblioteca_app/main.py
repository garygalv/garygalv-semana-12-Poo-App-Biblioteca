from servicios.biblioteca_servicio import BibliotecaServicio

def mostrar_menu():
    print("\n" + "═" * 50)
    print("     SISTEMA DE BIBLIOTECA DIGITAL - Semana 12")
    print("═" * 50)
    print("1. Agregar libro")
    print("2. Quitar libro")
    print("3. Registrar usuario")
    print("4. Dar de baja usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libros por título")
    print("8. Buscar libros por autor")
    print("9. Buscar libros por categoría")
    print("10. Listar libros prestados a un usuario")
    print("11. Listar todos los libros disponibles")
    print("0. Salir")
    print("═" * 50)

def main():
    biblioteca = BibliotecaServicio()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("\n¡Gracias por usar el sistema! 👋")
            break

        elif opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")
            print(biblioteca.agregar_libro(titulo, autor, categoria, isbn))

        elif opcion == "2":
            isbn = input("ISBN del libro a quitar: ")
            print(biblioteca.quitar_libro(isbn))

        elif opcion == "3":
            nombre = input("Nombre del usuario: ")
            id_usuario = input("ID único del usuario: ")
            print(biblioteca.registrar_usuario(nombre, id_usuario))

        elif opcion == "4":
            id_usuario = input("ID del usuario a dar de baja: ")
            print(biblioteca.dar_baja_usuario(id_usuario))

        elif opcion == "5":
            id_usuario = input("ID del usuario: ")
            isbn = input("ISBN del libro: ")
            print(biblioteca.prestar_libro(id_usuario, isbn))

        elif opcion == "6":
            id_usuario = input("ID del usuario: ")
            isbn = input("ISBN del libro a devolver: ")
            print(biblioteca.devolver_libro(id_usuario, isbn))

        elif opcion == "7":
            texto = input("Texto a buscar en título: ")
            resultados = biblioteca.buscar_por_titulo(texto)
            if resultados:
                print("\nResultados:")
                for libro in resultados:
                    print(f"  - {libro}")
            else:
                print("No se encontraron libros.")

        elif opcion == "8":
            texto = input("Texto a buscar en autor: ")
            resultados = biblioteca.buscar_por_autor(texto)
            if resultados:
                print("\nResultados:")
                for libro in resultados:
                    print(f"  - {libro}")
            else:
                print("No se encontraron libros.")

        elif opcion == "9":
            cat = input("Categoría exacta: ")
            resultados = biblioteca.buscar_por_categoria(cat)
            if resultados:
                print("\nResultados:")
                for libro in resultados:
                    print(f"  - {libro}")
            else:
                print("No se encontraron libros en esa categoría.")

        elif opcion == "10":
            id_usuario = input("ID del usuario: ")
            prestados = biblioteca.listar_prestados_usuario(id_usuario)
            if prestados is None:
                print("Usuario no encontrado.")
            elif prestados:
                print(f"\nLibros prestados a {id_usuario}:")
                for libro in prestados:
                    print(f"  - {libro}")
            else:
                print("El usuario no tiene libros prestados.")

        elif opcion == "11":
            todos = biblioteca.listar_todos_libros()
            if todos:
                print("\nLibros disponibles:")
                for libro in todos:
                    print(f"  - {libro}")
            else:
                print("No hay libros registrados.")

        else:
            print("Opción inválida. Intenta nuevamente.")

if __name__ == "__main__":
    main()