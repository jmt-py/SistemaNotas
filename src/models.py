
import json
import os.path

from utils import CampoVacio, MayorQueCero
BASE_DIR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
archivo_estudiantes= os.path.join(BASE_DIR,"data","gestionestudiantes.json")

class Estudiante:
    def __init__(self, nombre: str, edad: int, id: str):
        if not nombre:
            raise CampoVacio("El campo 'nombre' no puede estar vacio.")
        if edad<0:
            raise MayorQueCero("La edad no puede ser menor a cero.")

        self.nombre = nombre
        self.edad = edad
        self.id = id
        self.notas=[]

    def agregar_nota(self, nota:float):
        self.notas.append(nota)

    def promedio(self):
        if len(self.notas)==0:
            return 0
        else:
            return sum(self.notas)/len(self.notas)
    def __str__(self):
        return f"Nombre: {self.nombre} | Edad: {self.edad} | ID: {self.id} | Notas: {self.notas} | Promedio: {self.promedio():.2f} |"

    def to_dict(self):
        estudiante={"nombre":self.nombre, "edad":self.edad, "id":self.id, "notas":self.notas}
        return estudiante

    @classmethod
    def from_dict(cls, data):
        estudiante=Estudiante(data["nombre"], data["edad"], data["id"])
        estudiante.notas=data.get("notas",[])
        return estudiante


class GestorEstudiantes:
    def __init__(self):
        self.lista=[]
        self.contador=0
        self.cargar_json()

    def agregar_estudiante(self, estudiante:Estudiante):
        if self.buscar_por_id(estudiante.id) is None:
            self.lista.append(estudiante)
            self.guardar_json()
            return True
        else:
            return False


    def listar_estudiantes(self):
        lista_estudiantes=""
        if len(self.lista)==0:
            return f"Aun no se registraron estudiantes."

        lista_estudiantes+=f"{'NOMBRE':<15}{'EDAD':^6}{'ID':^12}{'PROMEDIO':^4}\n"
        lista_estudiantes+=("_"*42+"\n")
        for estudiante in self.lista:
            lista_estudiantes+=f"{estudiante.nombre:<15}{estudiante.edad:^6}{estudiante.id:^12}{estudiante.promedio():<4.2f}\n"
        lista_estudiantes+=("_"*42+"\n")
        return lista_estudiantes



    def buscar_por_id(self, id):
        for estudiante in self.lista:
            if estudiante.id.lower()==id.lower():
                return estudiante
        else:
            return None

    def eliminar_estudiante(self, id):
        estudiante=self.buscar_por_id(id)
        if estudiante is None:
            return False
        else:
            self.lista.remove(estudiante)
            self.guardar_json()
            return True

    def crear_id(self, nombre:str):
        id=f"{nombre[0:3:].upper()}"+f"{str(self.contador).zfill(3)}"
        self.contador+=1
        return id

    def guardar_json(self):
        dict_estudiantes={"contador":self.contador,
                          "estudiantes":[e.to_dict() for e in self.lista]}

        if not os.path.exists(os.path.join(BASE_DIR,"data")):
            os.makedirs(os.path.join(BASE_DIR,"data"))

        with open(archivo_estudiantes, "w", encoding="utf-8") as file:
            json.dump(dict_estudiantes,file, indent=4, ensure_ascii=False)


    def cargar_json(self):
        if not os.path.exists(archivo_estudiantes):
            self.contador=0
            self.lista=[]
            return
        with open(archivo_estudiantes, "r", encoding="utf-8") as file:
            datos=json.load(file)
            self.lista=[Estudiante.from_dict(e) for e in datos["estudiantes"]]
            self.contador=datos["contador"]
            return

