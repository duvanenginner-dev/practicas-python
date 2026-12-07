#Una clase Contacto con nombre y teléfono, y un Gestor con un diccionario.
#Un método que guarda todos los contactos en un CSV.
#Un método que los carga al iniciar.
#Prueba: agrega dos contactos, cierra el programa, ábrelo de nuevo y confirma que siguen ahí.

import csv
import os

class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono


class Gestor:
    def __init__ (self):
        self.agenda = {}
        self.cargar_contactos_csv()

    def add_contactos(self, nombre, telefono):
        if telefono not in self.agenda:
            self.agenda[telefono] = Contacto(nombre, telefono)

    def guardar_contactos_csv(self):
        with open('contactos.csv', mode='w', newline='') as file:
            escritorio = csv.DictWriter(file, fieldnames=['Nombre', 'Telefono'])
            escritorio.writeheader()
            for contacto in self.agenda.values():
                escritorio.writerow({'Nombre': contacto.nombre, 'Telefono': contacto.telefono})

    def cargar_contactos_csv(self):
        if os.path.exists('contactos.csv'):
            with open('contactos.csv', mode='r') as file:
                escritorio = csv.DictReader(file)
                for row in escritorio:
                    self.add_contactos(row['Nombre'], row['Telefono'])

    def listar_contactos(self):
        for contacto in self.agenda.values():
            print(f"Nombre: {contacto.nombre}, Telefono: {contacto.telefono}")

gestor = Gestor()
gestor.add_contactos("Juan Perez", "123456789")
gestor.add_contactos("Maria Lopez", "987654321")
gestor.guardar_contactos_csv()
gestor.listar_contactos()