es_igual_que = 5 == 6
es_diferente_que = 5 != 6
es_mayor_que = 5 > 6
es_menor_que = 5 < 6
es_mayor_igual_que = 5 >= 6
es_menor_igual_que = 5 <= 6 

print(f"{5} es_igual_que {6}: ", es_igual_que)
print(f"{5} es_diferente_que {6}: ", es_diferente_que)             
print(f"{5} es_mayor_que {6}: ", es_mayor_que)
print(f"{5} es_menor_que {6}: ", es_menor_que)
print(f"{5} es_mayor_igual_que {6}: ", es_mayor_igual_que)
print(f"{5} es_menor_igual_que {6}: ", es_menor_igual_que)


a = 5
b = 10
c = 20
comparacion= a + b < c
print(f"{a} + {b} < {c}: ", comparacion)

#comparar usuario y contraseña, si son correctos o no
usuario = "dalto"
contrasena = "1234"
usuario_ingresado = input("Ingrese su usuario: ")
contrasena_ingresada = input("Ingrese su contraseña: ")
print("Usuario correcto: ", usuario_ingresado == usuario)
print("Contraseña correcta: ", contrasena_ingresada == contrasena)
