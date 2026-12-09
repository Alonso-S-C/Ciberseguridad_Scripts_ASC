#Programa para contar palabras de archivode texto
import matplotlib.pyplot as plt
def leer_archivo(nombre_archivo):
        with open(nombre_archivo, "r") as archivo:
            contenido = archivo.read()

        contenido_limpio = contenido.lower()
        contenido_limpio = contenido_limpio.replace(" ", "")
        contenido_limpio = contenido_limpio.replace("\n", "")
        contenido_limpio = contenido_limpio.replace("\t", "")
        contenido_limpio = contenido_limpio.replace("é", "e")
        contenido_limpio = contenido_limpio.replace("á", "a")
        contenido_limpio = contenido_limpio.replace("í", "i")
        contenido_limpio = contenido_limpio.replace("ó", "o")
        return contenido_limpio


def contar_letras(contenido_limpio):
      diccionario={}
      if contenido_limpio is None:
            return None
      for letra in contenido_limpio:
            if letra in diccionario:
                  diccionario[letra] += 1
            else:
                  diccionario[letra] = 1
      return diccionario

def graficar_frecuencia(frecuencia):
      if frecuencia is None:
            return
      caracteres = list(frecuencia.keys())
      valores = list(frecuencia.values())
      plt.bar(caracteres, valores)
      plt.xlabel('Caracteres')
      plt.ylabel('Frecuencia')
      plt.title('Frecuencia de caracteres en el archivo de texto')
      plt.show()

def identifica_moda(frecuencias):
      max_frecuencia = max(frecuencias.values())
      moda = [letra for letra, frecuencia in frecuencias.items() if frecuencia == max_frecuencia]
      return moda
      
if __name__ == "__main__":
      nombre_archivo = input("Ingrese el nombre del archivo")
      archivo = leer_archivo(nombre_archivo)
      frecuencia_letras = contar_letras(archivo)
      print("Frecuencia de letras", frecuencia_letras)
      graficar_frecuencia(frecuencia_letras)
      moda = identifica_moda(frecuencia_letras)
      print("La letra con mayor frecuencia es:", moda)