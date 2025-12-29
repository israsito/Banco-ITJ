'''
Created on 27 may. 2024

@author: DELL
'''

from poo.base import Datos, FechaHora, Formato

class Movimientos:
    
    def __init__(self, nmov, ncue, sal, n = 0):
        self.__nmov = nmov
        print(f"NO. MOVIMIENTO: {nmov}")
        self.__fecham = FechaHora().fechas()
        print(f"Fecha de apertura: {self.__fecham}")
        self.__sal = sal
        print(f"SALDO ACTUAL: {self.__sal}")
        if n == 0:
            self.__mon = sal
            self.__tipo = 'D'
        else:
            self.__tipo()
        self.__actmov = True
        self.__ncue = ncue
        
    def titulos(self, n=0):
        obf = Formato()
        print(f"| {obf.cen('NO. MOVI',7)}", end='')
        print(f"| {obf.cen('FECHA',13)}", end='')
        print(f"| {obf.cen('TIPO DE MOV',15)}", end='')
        print(f"| {obf.cen('MONTO',15)} |", end='')
        if n == 1:
            print(f" {obf.cen('EST. MOVIMIENTO', 15)} |", end='')
            print(f" {obf.cen('NO. CUENTA', 7)} |")
        else:
            print()
    
    def mostrar(self, n=0):
        obf = Formato()
        print(f"| {obf.cen(self.__nmov, 7)}", end='')
        print(f"| {obf.cen(self.__fecham, 13)}", end='')
        print(f"| {obf.cen(self.__tipo, 15)}", end='')
        print(f"| {obf.cen(obf.mon(self.__mon), 15)} |", end='')
        if n == 1:
            print(f" {obf.cen('VIGENTE' if self.__actmov else 'CANCELADO', 15)} |", end='')
            print(f" {obf.cen(self.__ncue, 7)} |")    
            
    def __tipo(self):
        op = 0
        print('1 --> DEPOSITO')
        print('2 --> RETIRO')
        while op != 1 and op != 2:
            op = Datos().entero('CUÁL ES TU OPCIÓN?')
            if op == 1:
                self.__monto(op)
            if op == 2: 
                self.__monto(op)           
        
        
    def __monto(self, n):
        self.__mon = 0
        if n == 1:
            while self.__mon < 1:
                self.__mon = Datos().real('MONTO A DEPOSITAR')
                self.__sal += self.__mon
        if n == 2:
            while self.__mon < 1 or self.__mon > self.__sal:
                self.__mon = Datos().real('MONTO A RETIRAR')
            self.__sal -= self.__mon
        self.__tipo = 'D' if n == 1 else 'R'
        
    def movimientoc(self):
        if self.__tipo == 'D':
            self.__sal -= self.__mon
        if self.__tipo == 'R':
            self.__sal += self.__mon
        return self.__sal
            
    def activo(self):
        return self.__actmov
    
    def cancelar(self):
        self.__actmov = False
    
    def nmovimiento(self):
        return self.__nmov
    
    def saldo(self):
        return self.__sal
    
    def ncuenta(self):
        return self.__ncue
    
    def monto(self):
        if self.__tipo == 'D':
            return self.__mon
        else:
            return - self.__mon
