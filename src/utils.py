
class ErrorSistemaNotas(Exception):
    pass

class CampoVacio(ErrorSistemaNotas):
    def __str__(self):
        return f"Este campo no puede estar vacio."

class MayorQueCero(ErrorSistemaNotas):
    def __str__(self):
        return f"La edad no puede ser menor a cero."



def cadena_no_vacia(cadena:str )->str:
    while True:
        valor=input(cadena).strip()
        if not valor:
            print(f"Este campo no puede estar vacio.")
            continue
        else:
            return valor

def entero_no_vacio(mensaje:str)->int:
    while True:
        valor=input(mensaje)
        if not valor.strip():
            print(f"Este campo no puede estar vacio.")
            continue
        try:
            return int(valor)
        except ValueError:
            print("Debes ingresar un numero valido")

def decimal_no_vacio(mensaje:str)->float:
    while True:
        valor=input(mensaje)
        if not valor.strip():
            print(f"Este campo no puede estar vacio")
            continue
        try:
            numero=float(valor)
            if numero<0:
                print(f"Este campo no puede ser menor a cero.")
                continue
            return numero
        except ValueError:
            print("Debes ingresar un numero valido decimal >=0 ")



