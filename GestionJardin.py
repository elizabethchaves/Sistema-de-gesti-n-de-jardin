import os

class Persona:
    def __init__(self, nombre: str, identificaion : str, dni : int):
        self._nombre = nombre
        self._identificaion = identificaion
        self._dni = dni
       

    def Cuidar(self):
        pass
#----------------------------------------------------------------
    
class Dueño(Persona):

    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre(self, nombre : str):
        self._nombre = nombre

    @property
    def identificaion(self):
        return self._identificaion  
    @identificaion.setter
    def identificaion(self, identificaion :str): 
        self._identificaion = identificaion

    @property
    def dni(self):
        return self._dni
    @dni.setter
    def dni(self, dni : int):
        self._dni = dni

    def Cuidar(self):
        print(f"\nSoy {self.nombre} y estoy Sembrando distintas semillas de flores")
        print(f"mi identificación es: {self.identificaion} - mi dni es: {self.dni}\n")

#----------------------------------------------------------------

class HijoDelDueño(Persona):

    def getNombre(self):
        return self._nombre
    def setNombre(self, nombre : str):
        self._nombre = nombre

    def getIdentificaion(self):
        return self._identificaion
    def setIdentificaion(self, identificaion :str):
        self._identificaion = identificaion

    def getDni(self):
        return self._dni
    def setDni(self, dni : int):
        self._dni = dni        

    def Cuidar(self):
        print(f"Soy {self.getNombre()} y estoy cuidando a los arboles para que no se apesten")
        print(f"mi identificación es: {self.getIdentificaion()} - mi dni es: {self.getDni()}\n")

#----------------------------------------------------------------

class Herramienta:
    def __init__(self, nombre: str, tamaño: str):
        self._nombre = nombre
        self._tamaño = tamaño

    def __str__(self):
        return f" {self._nombre}, Tamaño: {self._tamaño}"

#----------------------------------------------------------------

class Empleado(Persona):
    def __init__(self, nombre : str, identificaion : str, dni : int , pico : Herramienta, pala : Herramienta):
        super().__init__(nombre, identificaion, dni)
        self._pico = pico
        self._pala = pala

    def getNombre(self):
        return self._nombre
    def setNombre(self, nombre : str):
        self._nombre = nombre

    def getIdentificaion(self):
        return self._identificaion
    def setIdentificaion(self, identificaion :str):
        self._identificaion = identificaion

    def getDni(self):
        return self._dni
    def setDni(self, dni : int):
        self._dni = dni       

    def getPico(self):
        return self._pico 
    def setPico(self, pico : Herramienta):
        self._pico = pico  

    def getPala(self):
        return self._pala    
    def setPala(self, pala : Herramienta):
        self._pala = pala

    def Cuidar(self):
        print(f"Soy {self.getNombre()} y estoy usando mi {self.getPico()} y mi {self.getPala()}. para poder podar arboles , arbustos y regar") 
        print(f"mi identificación es: {self.getIdentificaion()} - mi dni es: {self.getDni()}\n")

#----------------------------------------------------------------

def main():

    os.system('cls')

    # Crear instancias de Herramienta
    pico = Herramienta("Pico", "Mediano")
    pala = Herramienta("Pala", "Grande")

    # Crear instancia de hijo
    print(f"ingrese los datos del hijo:\n")
    nombre = input("Nombre: ")
    identificaion = input("Identificación: ")   
    dni = int(input("DNI: "))
    hijo = HijoDelDueño(nombre, identificaion, dni)

    # Crear instancia de dueño
    dueño1 = Dueño("", "", 0)
    dueño1.nombre = "federico"  
    dueño1.identificaion = "dueño"
    dueño1.dni = 45689541

    # Crear instancia de empleado
    empleado1 = Empleado("", "", 0, pico, pala)
    empleado1.setNombre("Juan")
    empleado1.setDni(35485659)
    empleado1.setIdentificaion("empleado")
    

    lista = list()

    lista.append(dueño1)
    lista.append(hijo)  
    lista.append(empleado1)
    i=Persona("","",0)
    for i in lista:
        i.Cuidar()

if __name__ == "__main__":
    main()   
                      
        
        
        
        
        
        
        
        