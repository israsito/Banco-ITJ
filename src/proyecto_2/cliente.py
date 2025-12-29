'''
Created on 27 may. 2024

@author: DELL
'''

from poo.base import Datos, Menu, Formato

class Clientes:
    
    def __init__(self, ncli):
        obd = Datos()
        self.__ncli = ncli
        print(f"NO. CLIENTE: {ncli}")
        self.__ape = obd.cadena('APELLIDO DEL CLIENTE').upper()
        self.__nomcli = obd.cadena('NOMBRE DEL CLIENTE').upper()
        self.__dir = obd.cadena('DIRECCIÓN').upper()
        self.__tel = -1
        while self.__tel < 0:
            self.__tel = obd.entero('NO TELÉFONO')
        self.__sexo = self.sexo()
        self.__ccue = 0
        self.__actcli = True
        
    def titulos(self, n = 0):
        obf=Formato()
        print(f"| {obf.cen('NO. CLIENTE', 10)} ", end='')
        print(f"| {obf.cen('APELLIDOS', 30)} ", end='')
        print(f"| {obf.cen('NOMBRE', 25)} ", end='')
        print(f"| {obf.cen('DIRECCION', 25)} ", end='')
        print(f"| {obf.cen('TELEFONO',15)}",end='')
        print(f"| {obf.cen('SEXO',5)}",end='')
        print(f"| {obf.cen('C. CUENTA', 10)} |",end='')
        if n == 1:
            print(f" {obf.cen('ESTADO',15)} |")
        else:
            print()
        
    def mostrar(self, n = 0):
        obf = Formato()
        print(f"| {obf.izq(self.__ncli, 10)} ", end='')
        print(f"| {obf.izq(self.__ape, 30)} ", end='')
        print(f"| {obf.izq(self.__nomcli, 25)} ", end='')
        print(f"| {obf.izq(self.__dir, 25)} ", end='')
        print(f"| {obf.izq(self.__tel,15)}",end='')
        print(f"| {obf.cen(self.__sexo, 5)}",end='')
        print(f"| {obf.cen(self.__ccue, 10)} |",end='')
        if n == 1:
            print(f" {obf.cen('Activo' if self.__actcli else 'Dado de baja', 15)} |")
        else:
            print()
            
    def modificar(self):
        op = 0
        obd = Datos()
        obm = Menu('Modifcaciones de cliente', ['apellidos', 'nombre', 'dirección', 'teléfono', 'sexo'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.__ape = obd.cadena('NUEVO APELLIDO').upper()
                case 2:
                    self.__nomcli = obd.cadena('NUEVO NOMBRE').upper()
                case 3:
                    self.__dir = obd.cadena('NUEVA DIRECCION').upper()
                case 4:
                    self.__tel = -1
                    while self.__tel < 0:
                        self.__tel = obd.entero('NUEVO TELEFONO')
                case 5:
                    self.__sexo = self.sexo(1)
                    
    def sexo(self, n = 0):
        print('1 --> HOMBRE')
        print('2 --> MUJER')
        print('3 --> OTRO')
        op = 0
        while op != 1 and op != 2 and op != 3:
            op = Datos().entero('SEXO' if n == 0 else 'NUEVO SEXO')
            if op == 1:
                sex = 'H'
            elif op == 2:
                sex = 'M'
            elif op == 3:
                sex = Datos().cadena('ESCRIBE TU SEXO')
        return sex 
    
    def ncliente(self):
        return self.__ncli
    
    def ccuenta(self):
        return self.__ccue  
    
    def activo(self):
        return self.__actcli
    
    def cancelar(self):
        self.__actcli = False
    
    def nccuenta(self):
        self.__ccue += 1