from Account import Cuenta


dict_cuentas = {}
objeto_Account = Cuenta('Joe', 100, 'ContraseñaDeJoe')
dict_cuentas[0] = objeto_Account
print("El número de cuenta de Joe es 0")
objeto_Account = Cuenta('Mary', 12345, 'ContraseñaDeMary')
dict_cuentas[1] = objeto_Account
print("El número de cuenta de Mary es 1")
dict_cuentas[0].show()
dict_cuentas[1].show()
print()
print('Llamando a métodos de las dos cuentas...')
dict_cuentas[0].deposit(50, 'ContraseñaDeJoe')
dict_cuentas[1].withdraw(345, 'ContraseñaDeMary')
dict_cuentas[1].deposit(100, 'ContraseñaDeMary')
dict_cuentas[0].show()
dict_cuentas[1].show()

print()
nombreUsuario = input('¿Cuál es el nombre para la nueva cuenta de usuario? ')
saldoUsuario = int(input('¿Cuál es el saldo inicial para esta cuenta? '))
passUsuario = input('¿Cuál es la contraseña que deseas utilizar para esta cuenta? ')
objeto_Account = Cuenta(nombreUsuario, saldoUsuario, passUsuario)
dict_cuentas[2] = objeto_Account
print('Se ha creado una nueva cuenta, el número de cuenta es 2')
dict_cuentas[2].show()
dict_cuentas[2].deposit(100, passUsuario)
saldoUsuario = dict_cuentas[2].getBalance(passUsuario)
print()
print('Después de depositar 100, el saldo del usuario es:', saldoUsuario)
dict_cuentas[2].show()

while True:
    print()
    print('Presiona b para obtener el saldo')
    print('Presiona d para hacer un depósito')
    print('Presiona o para abrir una nueva cuenta')
    print('Presiona w para hacer un retiro')
    print('Presiona s para mostrar todas las cuentas')
    print('Presiona q para salir')
    print()
    accion = input('¿Qué deseas hacer? ')
    accion = accion.lower()
    print()

    if accion == 'b':
        print('*** Obtener Saldo ***')
        numeroCuentaUsuario = int(input('Por favor, ingresa el número de tu cuenta: '))
        passCuentaUsuario = input('Por favor, ingresa la contraseña: ')
        objeto_Cuenta = dict_cuentas[numeroCuentaUsuario]
        saldoActual = objeto_Cuenta.getBalance(passCuentaUsuario)
        if saldoActual is not None:
            print('Tu saldo es:', saldoActual)

    elif accion == 'd':
        print('*** Depósito ***')
        numeroCuentaUsuario = int(input('Por favor, ingresa el número de cuenta: '))
        montoDepositoUsuario = int(input('Por favor, ingresa la cantidad a depositar: '))
        passUsuario = input('Por favor, ingresa la contraseña: ')
        objeto_Cuenta = dict_cuentas[numeroCuentaUsuario]
        saldoActualizado = objeto_Cuenta.deposit(montoDepositoUsuario, passUsuario)
        if saldoActualizado is not None:
            print('Tu nuevo saldo es:', saldoActualizado)

    elif accion == 'o':
        print('*** Abrir Cuenta ***')
        nombreUsuario = input('¿Cuál es el nombre para la nueva cuenta de usuario? ')
        saldoInicialUsuario = int(input('¿Cuál es el saldo inicial para esta cuenta? '))
        passUsuario = input('¿Cuál es la contraseña que deseas utilizar para esta cuenta? ')
        objeto_Cuenta = Cuenta(nombreUsuario, saldoInicialUsuario, passUsuario)
        nextAccountNumber = len(dict_cuentas)
        dict_cuentas[nextAccountNumber] = objeto_Cuenta
        print('Tu nuevo número de cuenta es:', nextAccountNumber)
        print()

    elif accion == 's':
        print('Mostrar:')
        for numeroCuentaUsuario in dict_cuentas:
            objeto_Cuenta = dict_cuentas[numeroCuentaUsuario]
            print('    Número de cuenta:', numeroCuentaUsuario)
            objeto_Cuenta.show()

    elif accion == 'q':
        break

    elif accion == 'w':
        print('*** Retiro ***')
        numeroCuentaUsuario = int(input('Por favor, ingresa el número de tu cuenta: '))
        montoRetiroUsuario = int(input('Por favor, ingresa la cantidad a retirar: '))
        passUsuario = input('Por favor, ingresa la contraseña: ')
        objeto_Cuenta = dict_cuentas[numeroCuentaUsuario]
        saldoActualizado = objeto_Cuenta.withdraw(montoRetiroUsuario, passUsuario)
        if saldoActualizado is not None:
            print('Retiraste:', montoRetiroUsuario)
            print('Tu nuevo saldo es:', saldoActualizado)

    else:
        print('Lo siento, esa no es una acción válida. Por favor, intenta nuevamente.')

print('Hecho')