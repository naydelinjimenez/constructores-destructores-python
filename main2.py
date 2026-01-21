import os

class Estudiante:

    def __init__(self, nombre, carrera):
        self.nombre = nombre
        self.carrera = carrera

        # Mostrar en qué carpeta se guardan los archivos
        print("Ruta del proyecto:")
        print(os.getcwd())

        # Crear archivo
        self.archivo = open("registro.txt", "w")

        print("Constructor ejecutado")
        self.archivo.write("Estudiante creado: " + self.nombre + " - " + self.carrera + "\n")

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.carrera)

    def __del__(self):
        print("Destructor ejecutado")
        self.archivo.write("Estudiante eliminado: " + self.nombre + "\n")
        self.archivo.close()


print("Inicio del programa")

est1 = Estudiante("Naydelin", "Ingeniería en Sistemas")
est1.mostrar_datos()

# FORZAMOS la eliminación del objeto
del est1

print("Fin del programa")