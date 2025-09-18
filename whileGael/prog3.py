#prog3
#Gael Espinoza Ochoa
suma=0
t=0
r= "x"
while (r!="n") or (r!="N"):
    r=input("deseas continuar ¨{si}{No}")



    if (r == "si") or (r == "Si"):
        a = int(input("ingresa calificacion"))
        suma = suma + 1
        t=t+a
        prom = t / suma

    if (r == "no") or (r == "No"):
        break
print("el resultado es:", prom)
print("programa terminado")
