"""

 
 Sets.- 
  Es un tipo de datos para tener una coleccion de valores pero no tiene ni indice ni orden

  Set es una colección desordenada, inmutable* y no indexada. No hay miembros duplicados.
"""
print("\033c")

set1={"hola","123","123","mexico","holanda",123,3.1416}
print(set1)
#.add agrega el valor ingresado y se vuelve aleatoria la formacion
set1.add("Ganador")
print(set1)
#.pop retira un valor al azar
set1.pop()
print(set1)

#ejemplo Crear un programa que solicite los email de los alumnos de la UTD almacenar en una lista y posteriormente mostrar en pantalla los email sin duplicados
#Solucion 1
emails=[]

resp="si"
while resp=="si":
  emails.append(input("Ingresa un email: ").strip())
  opc=input("Deseas otra captura? (si/no)").lower().strip()

emails_set=set(emails)
emails=list(emails_set)
print(emails)

#Solucion 2
emails=[]

resp=True

while resp:
    emails.insert(0,input("Emails: ").strip())
    resp=input("deseas otra captura? (SI/NO)").strip().upper()
    if resp=="NO":
        resp=False
