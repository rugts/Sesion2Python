print("---------------")
print("\tSISTEMA DE CONTRO DE NOTAS")
print("----------------")
suma_notas=0
cantidad_cursos=0
nota_max=-1
nota_min=21
curso_mayor=""
curso_menor=""
continuar="s"
reporte_notas=""
while continuar.lower()=="s":
    print("Curso Nro", (cantidad_cursos+1))
    curso=input("Ingresar curso: ")
    nota=float(input("Ingresar nota[00-20]:"))
    if nota<0 or nota >20 or curso=="":
        print("error: notas limites inadecuadas o texto vacio")
    else: 
        suma_notas+=nota
        cantidad_cursos+=1
        reporte_notas+=f"{curso}: {nota}\n"
        if nota>nota_max:
            nota_max=nota
            curso_mayor=curso
        if nota<nota_min:
            nota_min=nota
            curso_menor=curso
        print("REGISTRO EXISTOSO")
    continuar=input("Deseas continuar? (s/n):")
print("******************************************")
print("\tREPORTE DE NOTAS")
print("******************************************")
promedio=suma_notas/cantidad_cursos
print("Curses:\n",reporte_notas)
print("Cursos evaluados:", cantidad_cursos)
print("Promedio:",promedio)
print("La nota maxim:",curso_mayor,"n=", nota_max)
print("La nota min:",curso_menor,"n=", nota_min)
if promedio>=13:
    print("Condicion academica: Aprobado")
elif promedio>=10.5:
    print("Condicion academica: Recuperacion")
else: 
    print("Condicion academica: Desaprobado")

