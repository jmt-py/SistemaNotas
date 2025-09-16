
import models
from ProyectosGithub.SistemaNotas.src.utils import CampoVacio, cadena_no_vacia, entero_no_vacio, MayorQueCero, \
    decimal_no_vacio


def main():
    gestorest=models.GestorEstudiantes()
    print(" - Bienvenido - \n")
    while True:

        try:
            print("\n1- Agregar estudiante.")
            print("2- Listar Estudiantes.")
            print("3- Buscar por ID. ")
            print("4- Eliminar Estudiante")
            print("5- Agregar nota a un estudiante.")
            print("6- Salir")
            op=int(input(": "))
            match op:
                case 1:
                    nombre_est=cadena_no_vacia("Nombre del estudiante: ")
                    edad_est=entero_no_vacio("Edad del estudiante: ")
                    id_est=gestorest.crear_id(nombre_est)
                    nuevo_estudiante=models.Estudiante(nombre_est, edad_est, id_est)
                    if gestorest.agregar_estudiante(nuevo_estudiante):
                        print(f"Estudiante '{nombre_est}' registrado correctamente.")
                    else:
                        print(f"El estudiante '{nombre_est}' e ID {id_est} ya fue registrado previamente.")

                case 2:
                   print(gestorest.listar_estudiantes())
                case 3:
                    id_est = cadena_no_vacia("ID del Estudiante a buscar: ")
                    estudiante = gestorest.buscar_por_id(id_est)
                    if estudiante:
                        print(estudiante)
                    else:
                        print(f"No se encontro al estudiante con ID: {id_est}")

                case 4:
                    id_est=cadena_no_vacia("ID del estudiante a eliminar: ")
                    if gestorest.eliminar_estudiante(id_est):
                        print(f"El estudiante con ID: {id_est} fue eliminado. ")
                    else:
                        print(f"El estudiante con ID {id_est} no fue encontrado.")

                case 5:
                    id_est=cadena_no_vacia("ID del estudiante a agregar nota: ")
                    estudiante=gestorest.buscar_por_id(id_est)
                    if estudiante:
                        nota=decimal_no_vacio("Ingrese la nota: ")
                        estudiante.agregar_nota(nota)
                        gestorest.guardar_json()
                        print("Nota registrada. ")
                    else:
                        print(f"Estudiante con ID {id_est} no fue encontrado")

                case 6:
                    print("Adios...")
                    break
        except (CampoVacio, MayorQueCero, ValueError) as e:
            print(f"Error: {e}")
if __name__=="__main__":
    main()