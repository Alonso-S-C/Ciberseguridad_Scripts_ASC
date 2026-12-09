def menu():
    while True:
        print("Seleccione una opción:")
        print("1. Encriptar un mensaje")
        print("2. Desencriptar un mensaje")
        print("3. Salir")
        opcion = input("Ingrese el número de la opción deseada: ")

        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Dame la llave de encriptamiento: ")
            mensaje_encriptado = encriptar(mensaje, clave)
            print("Mensaje encriptado:", mensaje_encriptado)
        elif opcion == "2":
            mensaje = input("Dame el mensaje a desencriptar: ")
            clave = input("Dame la llave de desencriptamiento: ")
            mensaje_desencriptado = desencriptar(mensaje, clave)
            print("Mensaje desencriptado:", mensaje_desencriptado)
        elif opcion == "3":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")


def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]

    return resultado


def desencriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]      

    return resultado


if __name__ == "__main__":
    menu()


#instalar git.org 
#instalar github y aparte en plataforma de informacion del tema para estudiar, para leer para el examen 