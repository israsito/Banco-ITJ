'''
Created on 27 may. 2024

@author: DELL
'''
from poo.base import Datos, Menu, Formato, FechaHora

class Cuentas:
    
    def __init__(self, ncue,  ncli):
        obd = Datos()
        self.__ncue = ncue
        print(f"NO. CUENTA: {ncue}")
        self.__nomcue = obd.cadena('NOMBRE DE LA CUENTA').upper()
        self.__suc = -1
        while self.__suc < 0:
            self.__suc = obd.entero('NO. SUCURSAL')
        self.__fechac = FechaHora().fechas()
        print(f"FECHA DE APERTURA: {self.__fechac}")
        self.__sal = 0
        while self.__sal < 1:
            self.__sal = obd.real('DEPOSITO INICIAL')
        self.__actcue = True
        self.__ncli = ncli
        
    
    def titulos(self, n = 0):
        obf = Formato()
        print(f"| {obf.cen('NO. CUENTA', 10)} ", end='')
        print(f"| {obf.cen('NOMBRE', 30)} ", end='')
        print(f"| {obf.cen('SUCURSAL', 25)} ", end='')
        print(f"| {obf.cen('F. APERTURA',15)}", end='')
        print(f"| {obf.cen('SALDO', 15)} |", end='')
        if n == 1:
            print(f" {obf.cen('ESTADO', 15)} |", end='')
            print(f" {obf.cen('NO. CLIENTE',15)} |")
        elif n == 2:
            print(f" {obf.cen('NO. CLIENTE',15)} |")
        else:
            print()
            
    def mostrar(self, n = 0):
        obf = Formato()
        print(f"| {obf.izq(self.__ncue, 10)} ", end='')
        print(f"| {obf.izq(self.__nomcue, 30)} ", end='')
        print(f"| {obf.izq(self.__suc, 25)} ", end='')
        print(f"| {obf.izq(self.__fechac,15)}", end='')
        print(f"| {obf.izq(obf.mon(self.__sal), 15)} |" , end='')
        if n == 1:
            print(f" {obf.cen('ACTIVO' if self.__actcue else 'DADA DE BAJA', 15)} |", end='')
            print(f" {obf.cen(self.__ncli, 15)} |")
        elif n == 2:
            print(f" {obf.cen(self.__ncli, 15)} |")
        else:
            print()
            
    def modificar(self):
        op = 0
        obd = Datos()
        obm = Menu('Modifcaciones de cuentas', ['nombre', 'sucursal', 'fecha de apertura'])
        while op != obm.salir():
            match op := obm.opcion():
                case 1:
                    self.__nomcue = obd.cadena('NUEVO NOMBRE DE LA CUENTA').upper()
                case 2:
                    self.__suc = -1
                    while self.__suc < 0:
                        self.__suc = obd.entero('NUEVO NO. SUCURSAL')
                case 3:
                    self.__fechac = FechaHora().fechas()
                    print(f"NUEVA FECHA DE APERTURA: {self.__fechac}")
                    
    def ncuenta(self):
        return self.__ncue
    
    def nccuenta(self, cue):
        self.__ncue = cue
    
    def saldo(self):
        return self.__sal
    
    def nsaldo(self, sal):
        self.__sal = sal
    
    def ncliente(self):
        return self.__ncli
    
    def activo(self):
        return self.__actcue
    
    def cancelar(self):
        self.__actcue = False