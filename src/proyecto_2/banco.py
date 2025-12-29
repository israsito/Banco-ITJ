'''
Created on 27 may. 2024

@author: DELL
'''

import pickle
from poo.base import Datos
from proyecto_2.cliente import Clientes
from proyecto_2.cuenta import Cuentas
from proyecto_2.movimiento import Movimientos
from _io import open

class Cliente:
    
    def __init__(self):
        self.__filecli = 'cliente.ahg'
    
    def __ncliente(self):
        try:
            with open(self.__filecli, 'rb') as obc:
                try:
                    while True:
                        cli = pickle.load(obc)
                except EOFError:
                    ncli = cli.ncliente() + 1
        except FileNotFoundError:
            ncli = 1
        return ncli
    
    def __actualizar(self, lista):
        with open(self.__filecli, 'wb') as obc:
            for cli in lista:
                pickle.dump(cli, obc)
            
    def nuevo(self):
        cli = Clientes(self.__ncliente())
        with open(self.__filecli, 'ab') as obc:
            pickle.dump(cli, obc)
        print('\nRegistro de cuenta')
        Cuenta().nueva(self.__ncliente() - 1)
                
    def lista(self):
        ban = True
        try:
            with open(self.__filecli, 'rb') as obc: 
                try: 
                    while True:
                        cli = pickle.load(obc)
                        if cli.activo():
                            if ban:
                                print('Lista de clintes')
                                cli.titulos()
                                ban = False
                            cli.mostrar()
                except EOFError:
                    print(f"\nFin de la lista")
        except FileNotFoundError:
            print('El archivo no existe')
    
    def buscar(self):
        ban = True
        try:
            with open(self.__filecli, 'rb') as obc:
                ncli = Datos().entero('NO. DE CLIENTE A BUSCAR')
                try:
                    while True:
                        cli = pickle.load(obc)
                        if ncli == cli.ncliente():
                            print('Cliente encontrado...\n')
                            cli.titulos(1)
                            cli.mostrar(1)
                            ban = False
                            break
                except EOFError:
                    print(f"El cliente con No. tarjeta {ncli} no existe...")
            if not ban:
                Cuenta().mostrar(ncli)
        except FileNotFoundError:
            print('El archivo no existe...')
    
    def modificar(self):
        ban = True
        lista = []
        try:
            with open(self.__filecli, 'rb') as obc:
                ncli = Datos().entero('NO. DE CLIENTE A MODIFICAR')
                try:
                    while True:
                        cli = pickle.load(obc)
                        if ncli == cli.ncliente():
                            print('DATOS ACTUALES DEL CLIENTE\n')
                            cli.titulos()
                            cli.mostrar()
                            cli.modificar()
                            ban = False
                        lista.append(cli)
                except EOFError:
                    pass
            if ban:
                print(f"El cliente con No. tarjeta {ncli} no existe...")
            else:
                self.__actualizar(lista)
        except FileNotFoundError:
            print('El archivo no existe...')
    
    def bajas(self):
        ban = True
        try:
            with open(self.__filecli, 'rb') as obc: 
                try: 
                    while True:
                        cli = pickle.load(obc)
                        if ban:
                            if not cli.activo():
                                print('Lista de clintes dados de baja')
                                cli.titulos()
                                ban = False
                        if not cli.activo():
                            cli.mostrar()
                except EOFError:
                    print(f"\nFin de la lista bajas")
        except FileNotFoundError:
            print('El archivo no existe')
            
    def nccuentas(self, ncli):
        lista = []
        with open(self.__filecli, 'rb') as obc:
            try:
                while True:
                    cli = pickle.load(obc)
                    if ncli == cli.ncliente():
                        cli.nccuenta()
                    lista.append(cli)
            except EOFError:
                pass
        self.__actualizar(lista)
        
    def activo(self, ccue):
        lista = []
        ban = True
        with open(self.__filecli, 'rb') as obc:
            try:
                while True:
                    cli = pickle.load(obc)
                    if ccue == cli.ccuenta():
                        cli.cancelar()
                        ncli = cli.ncliente()
                        ban = False
                    lista.append(cli)
            except EOFError:
                pass
        if not ban:
            print(f"CLIENTE {ncli} SIN CUENTAS CON FONDO ACTIVAS, DADO DE BAJA...")
            self.__actualizar(lista)
            
class Cuenta:
    
    def __init__(self):
        self.__filecue = 'cuenta.ahg'
    
    def __ncuenta(self):
        try:
            with open(self.__filecue, 'rb') as obcu:
                try:
                    while True:
                        cue = pickle.load(obcu)
                except EOFError:
                    ncue = cue.ncuenta() + 1
        except FileNotFoundError:
            ncue = 1
        return ncue
    
    def __actualizar(self, lista):
        with open(self.__filecue, 'wb') as obcu:
            for cue in lista:
                pickle.dump(cue, obcu)
                
    def nueva(self, ncli):
        ncue = self.__ncuenta()
        cue = Cuentas(ncue, ncli)
        with open(self.__filecue, 'ab') as obcu:
            pickle.dump(cue, obcu)
        print('\nRegistro de movimiento')
        Cliente().nccuentas(ncli)
        Movimiento().nuevo(ncue, self.saldo(ncue))
        
    def nueva2(self):
        try:
            with open(self.__filecue, 'rb') as obcu:
                ncli = Datos().entero('NO. CLIENTE A CREAR NUEVA CUENTA?')
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if ncli == cue.ncliente():
                            self.nueva(ncli)
                            break
                except EOFError:
                    print(f"EL CLIENTE DE NO. {ncli} NO EXISTE...")
        except FileNotFoundError:
            print('El archivo no existe')
            
    def lista(self):
        ban = True
        try:
            with open(self.__filecue, 'rb') as obcu:
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if cue.activo():
                            if ban:
                                print('Lista de cuentas')
                                cue.titulos(2)
                                ban = False
                            cue.mostrar(2)
                except EOFError:
                    pass
        except FileNotFoundError:
            print('El archivo no existe')
            
    def buscar(self):
        ban = True
        try:
            with open(self.__filecue, 'rb') as obcu:
                ncue = Datos().entero('NO. DE LA CUENTA A BUSCAR')
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if ncue == cue.ncuenta():
                            print('Cuenta encontrada...\n')
                            cue.titulos(1)
                            cue.mostrar(1)
                            print('\nMOVIMIENTOS DE LA CUENTA')
                            ban = False
                            break
                except EOFError:
                    print(f"La cuenta {ncue} no existe...")
            if not ban:
                Movimiento().mostrar(ncue)
                pass
        except FileNotFoundError:
            print('El archivo no existe...')
                  
    def modificar(self):
        ban = True
        lista = []
        try:
            with open(self.__filecue, 'rb') as obcu:
                ncue = Datos().entero('NO. CUENTA A MODIFICAR')
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if ncue == cue.ncuenta():
                            print('DATOS ACTUALES DE LA CUENTA\n')
                            cue.titulos()
                            cue.mostrar()
                            cue.modificar()
                            ban = False
                        lista.append(cue)
                except EOFError:
                    pass
            if ban:
                print(f"El numero de cuenta {ncue} no existe...")
            else:
                self.__actualizar(lista)
        except FileNotFoundError:
            print('El archivo no existe...')
            
    def bajas(self):
        ban = True
        try:
            with open(self.__filecue, 'rb') as obcu:
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if not cue.activo():
                            if ban:
                                print('Lista de cuentas dadas de baja')
                                cue.titulos()
                                ban = False
                            cue.mostrar()
                except EOFError:
                    pass
        except FileNotFoundError:
            print('El archivo no existe')
            
    def mostrar(self, ncli):
        try:
            with open(self.__filecue, 'rb') as obcu:
                try:
                    while True:
                        cue = pickle.load(obcu)
                        if ncli == cue.ncliente():
                            print(f"\nCUENTA NO. {cue.ncuenta()}")
                            cue.titulos(1)
                            cue.mostrar(1)
                            print(f"\nMOVIMIENTOS DE LA CUENTA {cue.ncuenta()}")
                            Movimiento().mostrar(cue.ncuenta())
                except EOFError:
                    pass
        except FileNotFoundError:
            print('El archivo no existe')
            
    def saldo(self, ncue):
        with open(self.__filecue, 'rb') as obcu:
            try:
                while True:
                    cue = pickle.load(obcu)
                    if ncue == cue.ncuenta():
                        sal = cue.saldo()
            except EOFError:
                pass
        return sal
    
    def nsaldo(self, ncue, nsal):
        lista = []
        ban = False
        with open(self.__filecue, 'rb') as obcu:
            try:
                while True:
                    cue = pickle.load(obcu)
                    if ncue == cue.ncuenta():
                        ncli = cue.ncliente()
                        cue.nsaldo(nsal)
                        ban = False
                    lista.append(cue)
            except EOFError:
                pass
        if not ban:
            self.__actualizar(lista)
            self.activo(ncli)
                 
    def activo(self, ncli):
        ban = True
        lista = []
        ccue = 0
        with open(self.__filecue, 'rb') as obcu:
            try:
                while True:
                    cue = pickle.load(obcu)
                    if ncli == cue.ncliente():
                        if cue.saldo() == 0:
                            cue.cancelar()
                            ccue += 1
                            ban = False
                    lista.append(cue)
            except EOFError:
                pass
        if not ban:
            print(f"CUENTAS CANCELADAS DE CLIENTE {ncli}: {ccue} ")
            self.__actualizar(lista)
            Cliente().activo(ccue)
                       
class Movimiento:
    
    def __init__(self):
        self.__filem = 'movimiento.ahg'
        
    def __nmovimiento(self):
        try:
            with open(self.__filem, 'rb') as obm:
                try:
                    while True:
                        mov = pickle.load(obm)
                except EOFError:
                    nmov = mov.nmovimiento() + 1
        except FileNotFoundError:
            nmov = 1
        return nmov
    
    def __actualizar(self, lista):
        with open(self.__filem, 'wb') as obm:
            for mov in lista:
                pickle.dump(mov, obm)
    
    def nuevo(self, ncue, sal, n = 0):
        mov = Movimientos(self.__nmovimiento(), ncue, sal, n)
        with open(self.__filem, 'ab') as obm:
            pickle.dump(mov, obm)
        
            
    def nuevo2(self):
        ban = True
        try:
            with open(self.__filem, 'rb') as obm:
                ncue = Datos().entero('NO. CUENTA A HACER UN MOVIMIENTO')
                try:
                    while True:
                        mov = pickle.load(obm)
                        if ncue == mov.ncuenta():
                            ban = False
                except EOFError:
                    nmov = mov.nmovimiento()
            if not ban:
                self.nuevo(ncue, Cuenta().saldo(ncue), 1)
                nsal = self.saldo(nmov + 1, ncue)
                Cuenta().nsaldo(ncue, nsal)
        except FileNotFoundError:
            print('El archivo no existe')
                            
            
    def cancelar(self):
        ban = True
        try:
            with open(self.__filem, 'rb') as obm:
                nmov = Datos().entero('NO. MOVIMIENTO A CANCELAR')
                try:
                    while True:
                        mov = pickle.load(obm)
                        if nmov == mov.nmovimiento():
                            if mov.monto() <= mov.saldo():
                                ncue = mov.ncuenta()
                                mov.titulos()
                                mov.mostrar()
                                op = Datos().entero('\nPARA ELIMINAR EL MOVIMIENTO PRESIONE [1]')
                                if op == 1:
                                    ban = False
                                    print('MOVIMIENTO ELIMINADO...')
                                else:
                                    print('EL MOVIMIENTO NO SE ELIMINO...')
                                break
                            else:
                                print('El monto del movimiento a cancelar es mayor al saldo...')
                except EOFError:
                    pass
            if not ban:
                print('MOVIMIENTO CANCELADO...')
                sal = self.__mactivo(nmov)
                Cuenta().nsaldo(ncue, sal)
        except FileNotFoundError:
            print('El archivo no existe')
            
    def mostrar(self, ncue):
        ban = True
        try:
            with open(self.__filem, 'rb') as obm:
                try:
                    while True:
                        mov = pickle.load(obm)
                        if ncue == mov.ncuenta():
                            if ban:
                                mov.titulos(1)
                                ban = False
                            mov.mostrar(1)
                except EOFError:
                    pass
        except FileNotFoundError:
            print('El archivo no existe')
            
    def saldo(self, nmov, ncue):
        with open(self.__filem, 'rb') as obm:
            try:
                while True:
                    mov = pickle.load(obm)
                    if ncue == mov.ncuenta():
                        if nmov == mov.nmovimiento():
                            sal = mov.saldo()
            except EOFError:
                pass
        return sal
    
    def __mactivo(self, nmov):
        lista = []
        with open(self.__filem, 'rb') as obm:
            try:
                while True:
                    mov = pickle.load(obm)
                    if nmov == mov.nmovimiento():
                        mov.cancelar()
                        nsal = mov.movimientoc()
                    lista.append(mov)
            except EOFError:
                pass
        self.__actualizar(lista)
        return nsal
        