
nombreCompleto = "fernando mendiz" #usando camelCase
nombre_completo = "fernando mendiz" #usando snake_case
#concatenar con el operador +
bienvenida = "Hola " + nombreCompleto + " bienvenido a python"
#fallo al concatenar con el operador f""
bienvenida2 = "Hola {nombre} bienvenido a python"
print (bienvenida2)
del bienvenida2 #ojo con esto, si lo llamas despues de borrarlo te dara error
#concatenar con el operador f""
bienvenida3 = f"Hola {nombre_completo} bienvenido a python"
numero = 40
numero += 1
print (nombre_completo)
print (numero)
print(bienvenida)
print(bienvenida3)
#operadores de pertenencia (in / not in)
print ("ola" in bienvenida) #existe un ola en "Hola fernando bienvenido a python"? por lo que es true
print ("ola" not in bienvenida) #si existe un ola en "Hola fernando bienvenido a python"? por lo que es false
print ("Ola" in bienvenida) #ojo lenguaje case sensitive, por lo que es false