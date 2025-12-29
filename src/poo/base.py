'''
Created on 14 feb. 2024

@author: DELL
'''

class Datos:
    
    def entero(self, msj='Escribe un número entero'):
        try:
            num = int(input(msj + '? ').strip())
        except ValueError:
            num = self.entero(msj)
        return num
    
    
    def real(self, msj='Escribe un número real'):
        try:
            num = float(input(msj + '? ').strip())
        except ValueError:
            num = self.real(msj)
        return num
    
    def caracter(self, msj='Escribe un carácter'):
        try:
            car = input(msj + '? ').strip()[0]
        except IndexError:
            car = self.caracter(msj)
        return car
    
    def cadena(self, msj='Escribe una cadena de texto'):
        try:
            cad = input(msj + '? ').strip()
            if len(cad) == 0:
                raise IndexError
        except IndexError:
            cad = self.cadena(msj)
        return cad 
    
class Menu:
    
    __titulo = ''
    __opciones = []
    
    def __init__(self, titulo='', opciones = None):
        if len(titulo) != 0:
            self.__titulo = titulo.upper()
            self.__opciones = opciones
            for pos in range(len(opciones)):
                self.__opciones[pos] = opciones[pos].upper()
        else:
            self.__titulo = Datos().cadena('Cual es el titulo del menú').upper()
            can = 0
            while can < 1:
                can = Datos().entero('Cual es la cantidad de opciones del menú')
            del self.__opciones[:]
            for x in range(can):
                self.__opciones.append(Datos().cadena(f"Opcion, {x+1}").upper())
        self.__opciones.append('SALIR')
            
        
    def __mostrar(self):
        print(f"\n<< {self.__titulo} >>")
        for pos in range(len(self.__opciones)):
            print(f"{pos + 1}) {self.__opciones[pos]}")
            
    def opcion(self):
        op = 0
        while op < 1 or op > len(self.__opciones):
            self.__mostrar()
            op = Datos().entero('CUAL ES TU OPCION')
        print()
        return op 
    
    
    def salir(self):
        return len(self.__opciones)
    
    
import locale
import datetime
    
class FechaHora:
    
    def __init__(self):
        locale.setlocale(locale.LC_ALL, 'es_MX.UTF-8')
        self.obfh = datetime.datetime.now()
        
    def fechal(self):
        return self.obfh.strftime('%A, %d de %B de %Y')
    
    def fechas(self):
        return self.obfh.strftime('%d/%m/%Y')
    
    def hora(self):
        return self.obfh.strftime('%I:%M:%S %p')
    
    def nacimiento(self, dia, mes, año):
        obfh = datetime.datetime(año, mes, dia)
        return obfh.strftime('%A, %d de %B de %Y')
        
    def edad(self, dia, mes, año):
        obfhn = datetime.datetime(año, mes, dia)
        edad = self.obfh.year - obfhn.year
        if self.obfh.month < obfhn.month:
            edad -= 1
        elif self.obfh.month == obfhn.month and self.obfh.day < obfhn.day:
            edad-= 1
        return edad
    
    
class Formato:
    
    def izq(self, val, tam):
        return str(val).strip().ljust(tam)[:tam]
    
    def der(self, val, tam):
        return str(val).strip().rjust(tam)[:tam]
    
    def cen(self, val, tam):
        return str(val).strip().center(tam)[:tam]
    
    def mon(self, val):
        return f"$ {val:,.2f}"
