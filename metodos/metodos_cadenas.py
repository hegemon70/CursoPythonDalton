cadena1="Hola soy Dalto"
cadena2 = "Bienvenido Maquinola"


#metodo dir muestra todos los posibles metodos de un objeto
print(dir(cadena1))
lista_metodo_cadena=dir(cadena1)
print(lista_metodo_cadena[0])
lista_metodo_int=dir(1)
print(dir(1))


mayus= cadena1.upper()
print(mayus)

capitaliza=mayus.capitalize()
print(capitaliza)

busqueda_find = cadena1.find("a")
busqueda_find_z = cadena1.find("z")
print(busqueda_find)
print(busqueda_find_z)

index_z = cadena1.index("z")

