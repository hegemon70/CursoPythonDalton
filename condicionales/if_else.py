#if condicion:
#    accion de ejecutar si la condicion es verdadera
#else:
#    accion de ejecutar si la condicion es falsa

edad = 12

if edad >= 18:
    print("Eres mayor de edad")
    print("forma parte del if")
else:
    print("Eres menor de edad")
    print("forma parte del else")

aviso_1 = "SISTEMA PROTEGIDO"
lon_aviso_1 =len(aviso_1)
aviso_2 ="Identifíquese para continuar"    
lon_aviso_2 =len(aviso_2)
d_p_m = {
    'espacio': " ",
    'linea': "─",#alt+196
    'lateral': "│",#alt+179
    'codo_superior_derecho': "┌",#alt+218
    'codo_superior_izquierdo' : "┐",#alt+191
    'codo_inferior_derecho' : "└",#alt+192
    'codo_inferior_izquierdo' : "┘",#alt+217
    'codo_medio_lateral_derecho' : "├",#alt+195
    'codo_medio_lateral_izquierdo' : "┤",#alt+180   
    'codo_medio_superior' : "┬",#alt+194
    'codo_medio_inferior' : "┴",#alt+193
    'codo_central' : '┼',#alt+197
    'linea_doble': "═",#alt+205
    'lateral_doble': "║",#alt+186
    'codo_superior_derecho_doble': "╔",#alt+201
    'codo_superior_izquierdo_doble' : "╗",#alt+187
    'codo_inferior_derecho_doble' : "╔",#alt+200
    'codo_inferior_izquierdo_doble' : "╗",#alt+188
    'codo_medio_lateral_derecho_doble' : "╠",#alt+204
    'codo_medio_lateral_izquierdo_doble' : "╣",#alt+185    
    'codo_medio_superior_doble' : "╦",#alt+203
    'codo_medio_inferior_doble' : "╩",#alt+202
    'codo_central_doble' : '╬'#alt+206
    }


marco_superior = f"{d_p_m['codo_superior_derecho']}{d_p_m['linea'] * 60}{d_p_m['codo_superior_izquierdo']}"
marco_inferior = f"{d_p_m['codo_inferior_derecho']}{d_p_m['linea'] * 60}{d_p_m['codo_inferior_izquierdo']}"

lon_marco_superior=len(marco_superior)
linea_vacia=f"{d_p_m['lateral']}{" " * (lon_marco_superior -2)}{d_p_m['lateral']}"
#linea_con_aviso_1=f"{d_p_m['lateral']}{" "*22}{aviso_1}{" "*21}{d_p_m['lateral']}"

print(marco_superior)
print(linea_vacia)
if (lon_aviso_1%2==0):
    ajuste_1 = 2
else :
    ajuste_1 = 3

if (lon_aviso_2%2==0):
    ajuste_2 = 2
else :
    ajuste_2 = 3
        
num_espacios_ante_aviso_1=(len(marco_superior)//2)-(lon_aviso_1//2)
num_espacios_tras_aviso_1=(len(marco_superior)//2)-(lon_aviso_1//2)-ajuste_1
num_espacios_ante_aviso_2=(len(marco_superior)//2)-(lon_aviso_2//2)
num_espacios_tras_aviso_2=(len(marco_superior)//2)-(lon_aviso_2//2)-ajuste_2
linea_con_aviso_1=f"{d_p_m['lateral']}{" " * num_espacios_ante_aviso_1}{aviso_1}{" "* (num_espacios_tras_aviso_1)}{d_p_m['lateral']}"
linea_con_aviso_2=f"{d_p_m['lateral']}{" " * num_espacios_ante_aviso_2}{aviso_2}{" "* (num_espacios_tras_aviso_2)}{d_p_m['lateral']}"
print(linea_con_aviso_1)
print(linea_vacia)
print(linea_con_aviso_2)
print(linea_vacia)
print(marco_inferior)
    
    
    
#comparar usuario y contraseña, si son correctos o no
usuario = "dalto"
contrasena = "1234"


usuario_ingresado = input("Ingrese su usuario:")
contrasena_ingresada = input("Ingrese su contraseña:")
if usuario_ingresado == usuario and contrasena_ingresada == contrasena:
    print("Usuario y contraseña correctos")
else:
    print("Usuario o contraseña incorrectos")

    
print("Fin del programa")

