<<z#prog4
#Gael Espinoza Ochoa
suma=0
t=0
r= "x"
while (r!="n") or (r!="N"):
    r=input("deseas continuar ¨{si}{No}")



    if (r == "si") or (r == "Si"):
        a = int(input("ingresa numero"))
        suma = suma + 1

        prom = a * 2
        print("el resultado es:", prom)
    if (r == "no") or (r == "No"):
        break

print("programa terminado")
