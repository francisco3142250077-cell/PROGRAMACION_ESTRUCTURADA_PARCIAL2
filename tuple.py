"""   

  Las tuplas se utilizan para almacenar varios elementos en una sola variable.

   Una tupla es una colección ordenada e inmutable .

   Las tuplas se escriben entre paréntesis.


"""


print("\033c")

paises1=("Mexico", "Canada", "EUA")
paises2={"Mexico", "Canada", "EUA"}
paises3=["Mexico", "Canada", "EUA"]

paises3[1]="Brasil"

print(paises1)
print(paises3)

varios=("hola", True, 33, 3.1416)

print(paises1)
#Ejemplo usando corchetes
print(paises2)

print(varios)
#(cuando no importa las posiciones)
for i in paises1:
    print (i)

#Ejemplo usando corchetes
for i in paises2:
    print (i)

#(cuando se trabaja la posicion)
for i in range(0,len(paises1)):
  print(paises1[i])

i=0
while i<3:
  print(paises1[i])
  i+=1
#Segunda variante
while i<len((paises1)):
  print(paises1[i])
  i+=1

print(f"el pais que inaugura la copa del mundo 2026 es : {paises1[0]}")

#NUEVA TUPLA
edades=(23,24,18,20,20,23,24,19,24)

cuantos=edades.count(24)
print(cuantos)

#Crear un programa que lea un numero y mencione en que posicion se encuentra (tupla)
edades=(23,24,18,20,20,23,24,19,24)
print(edades)
numero=int(input("ingresa un numero a buscar: "))
posicion=edades.index(numero)
print(f"el numero {numero} se encuentra en la posicion {posicion}")

numero=int(input("Dame un numero a buscar").strip())
posiciones=[]
for i in range (0,len(edades)):
  if edades[i]==numero:
    posiciones.append(i)

set_posiciones=tuple(posiciones)

for i in set_posiciones:
    print(f"el numero {numero} se encuentra en la posicion: {i} ")

#Cambiado a conjunto set
numero=int(input("Dame un numero a buscar").strip())
posiciones={""}
posiciones.clear()
for i in range (0,len(edades)):
  if edades[i]==numero:
    posiciones.add(i)

set_posiciones=tuple(posiciones)

for i in set_posiciones:
    print(f"el numero {numero} se encuentra en la posicion: {i} ")
