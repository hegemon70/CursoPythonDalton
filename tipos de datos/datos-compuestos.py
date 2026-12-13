lista = ["lucas Dalto","Soy Dalto",True,1.85] #lista de datos compuestos, puede contener cualquier tipo de dato
tupla = ("lucas Dalto","Soy Dalto",True,1.85) #tupla de datos compuestos, no puede contener cualquier tipo de dato, pero no se puede modificar
print(lista)
print(lista[0]) #accedo al primer elemento de la lista
lista[0] = "Dalto" #esto si se puede hacer, ya que las listas si se pueden modificar
#tupla[0] = "Dalto" #esto no se puede hacer, ya que las tuplas no se pueden modificar
print(lista[1]) #accedo al segundo elemento de la lista
print(lista[2]) #accedo al tercer elemento de la lista
print(lista[3]) #accedo al cuarto elemento de la lista
print(tupla)

#creando un conjunto (set) no puede contener duplicados y no se accede a los elementos por indice, ya que no tiene un orden definido
conjunto = {"lucas Dalto","Soy Dalto",True,1.85} #conjunto de datos compuestos, no puede contener duplicados
print(conjunto)
#print(conjunto[3]) #esto no se puede hacer, ya que los conjuntos no tienen un orden definido

#creaqndo un diccionario (dict) es una estructura de datos que almacena pares de clave-valor, #
# donde cada clave es única y se utiliza para acceder a su valor correspondiente
#es un json, es decir, un objeto de datos que se utiliza para representar información estructurada en formato de texto
diccionario = {"nombre":"lucas Dalto","apellido":"Soy Dalto","edad":30,"altura":1.85} #diccionario de datos compuestos, no puede contener duplicados en las claves
print(diccionario)
print(diccionario["nombre"]) #accedo al valor de la clave "nombre"
print(diccionario["apellido"]) #accedo al valor de la clave "apellido"
print(diccionario["edad"]) #accedo al valor de la clave "edad"
print(diccionario["altura"]) #accedo al valor de la clave "altura"

diccionario2 = {
    'nombre': 'lucas Dalto',
    'canal': 'Soy Dalto',
    'edad': 30,
    'altura': 1.85
}

print(diccionario2['canal']) #accedo a los valores del diccionario
#print(diccionario2[2]) #no accedo a los valores del diccionario ya que no tiene