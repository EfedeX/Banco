# Bank Version 1
# Single account
nombre_cuenta = 'Joe' 
saldo_cuenta = 100 
contrasenia_cuenta = 'soup'

while True:
  print()
  print('Presiona b para obtener tu saldo') 
  print('Presiona d para hacer un deposito')
  print('Presiona w para hacer un retiro') 
  print('Presiona s para mostrar la cuenta') 
  print('Presiona q para salir')
  print()
  action = input('¿Qué te gustaría hacer? ')
  action = action.lower()  # forzamos las minúsculas
  print()

  if action == 'b':
    contrasenia = input("Ingrese contrasenia: ")
    if contrasenia_cuenta == contrasenia:
      print("su saldo es: " + str(saldo_cuenta))
    else:
      print("Contrasenia incorrecta")
      
  if action == 'q':
    break
  
  if action == 'd':
    deposito= int(input("Escriba cuanto dinero va a depositar: "))
    saldo_cuenta += deposito
    print("Su saldo: " + str(saldo_cuenta))
    
  if action == 'w':
    retiro = int(input("Cuanto desea retirar? Ingrese: "))
    if retiro > saldo_cuenta:
      print("No alcanzan los fondos")
    else:
      saldo_cuenta -= retiro
      print("Saldo actual: " + str(saldo_cuenta))
  
  if action == 's':
    print("Su saldo actual es de: " + str(saldo_cuenta))
    