import os

def login(usuario, contraseña, intentos):
  if usuario == "usuario1" and contraseña == "asdasd":
    input("logeado con exito")
    os.system("clear")
  else:
    input("intento fallido (pulsa para continuar) ")

intentos = 3

while intentos > 0:
  usuario = input("introduce tu usuario: ")
  contraseña = input("contraseña: ")
  login(usuario, contraseña, intentos)
  intentos -=1
  print (f'te quedan {intentos}')
  if intentos == 0:
    print("se acabaron tus intentos")
    break
