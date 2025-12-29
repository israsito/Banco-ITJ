'''
Created on 27 may. 2024

@author: DELL
'''

import sys
print(sys.path)

from poo.base import Menu

from proyecto_2.banco import Cliente, Cuenta, Movimiento

def main():
    obcl = Cliente()
    obcu = Cuenta()
    obmo = Movimiento()
    op = 0
    obm = Menu('Banco', ['cliente', 'cuenta', 'movimiento'])
    while op != obm.salir():
        match op := obm.opcion():
            case 1:
                op1 = 0
                obm1 = Menu('Control de Cliente', ['nuevo', 'lista', 'buscar', 'modificar', 'bajas'])
                while op1 != obm1.salir():
                    match op1 := obm1.opcion():
                        case 1:
                            obcl.nuevo()
                        case 2:
                            obcl.lista()
                        case 3:
                            obcl.buscar()
                        case 4:
                            obcl.modificar()
                        case 5:
                            obcl.bajas()
            case 2:
                op2 = 0
                obm2 = Menu('control de  Cuenta', ['nueva', 'lista', 'buscar', 'modificar', 'bajas'])
                while op2 != obm2.salir():
                    match op2 := obm2.opcion():
                        case 1:
                            obcu.nueva2()
                        case 2:
                            obcu.lista()
                        case 3:
                            obcu.buscar()
                        case 4:
                            obcu.modificar()
                        case 5:
                            obcu.bajas()
            case 3:
                op3 = 0
                obm3 = Menu('control de movimientos', ['nuevo', 'cancelar'])
                while op3 != obm3.salir():
                    match op3 := obm3.opcion():
                        case 1:
                            obmo.nuevo2()
                        case 2:
                            obmo.cancelar()

if __name__ == '__main__':
    main()