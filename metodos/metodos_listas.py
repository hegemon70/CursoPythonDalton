

#creacion de una lista
lista = list(["fulanito","menganito","zutanito",23,2,5,True,15,0,5,236])

print(dir(lista))

#cantidad de elemantos de una lista
cantidad_elementos= len(lista)
print (cantidad_elementos)
print(lista)

#agregando un elemento a la lista (devuelve none   )
lista.append("jajajaja")
print(lista)
#agregando un elemento a lista en el indice
lista.insert(2,"toma mamá")
print(lista)
#concatenamos listas
lista.extend([False,2026])
print(lista)
#eliminando elemento indicado por el indice
lista.pop(0)
cantidad_elementos= len(lista)
print (cantidad_elementos)
print(lista)
#quitamos el ultimo (vale indice negativo, donde  -1 es el ultimo)
lista.pop(-1)
cantidad_elementos= len(lista)
print (cantidad_elementos)
print(lista)


#quitamos por su valor (si no existe salta excepcion)
lista.remove("toma mamá")
cantidad_elementos= len(lista)
print (cantidad_elementos)
print(lista)

#ordena la lista en orden ascendente (solo si no mixto [puede compara num y boleans])
lista_texto=lista.copy()
#lista.remove(True)
#lista.pop(-1)
lista.remove("menganito")
lista.remove("zutanito")
lista.remove("jajajaja")
print(lista)

lista.sort()
print(lista)
#ordena la lista en orden descendente
lista.sort(reverse=True)
print(lista)
#vaciar lista
lista.clear()
print(lista)

print(lista_texto)
lista_texto.remove(23)
lista_texto.remove(2)
lista_texto.remove(5)
lista_texto.remove(5)
lista_texto.remove(236)
lista_texto.remove(0)
lista_texto.remove(15)
lista_texto.remove(True)
lista_texto.remove(False)
print(lista_texto)

lista_texto.sort()
print(lista_texto)
#vuelve del reves sin ordenar
lista_texto.reverse()
print(lista_texto)