from io import open

def leer_letras(nombre):
    try:
        with open(nombre, 'r', encoding='utf-8') as archi:
            palabras = []
            ln = archi.readline()
            while ln:
                palabra = ln.strip()
                if palabra.isalpha():  
                    palabras.append(palabra)
                else:
                    print(f'Error en línea: "{palabra}" no es una palabra válida.')
                ln = archi.readline()

        if palabras:
            print("Palabras válidas encontradas:")
            for p in palabras:
                print("-", p)
            print("\nCantidad total de palabras válidas:", len(palabras))
        else:
            print("El archivo no contiene palabras válidas.")

    except FileNotFoundError:
        print('No existe el archivo llamado', nombre)
    except Exception as e:
        print(f'Ocurrió un error inesperado: {e}')
nombre = input('Digite nombre del archivo completo (ejemplo.txt): ')
leer_letras(nombre)