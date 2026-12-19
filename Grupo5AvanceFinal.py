###Usuarios
def usuarios():
    print("Bienvenido")
    while True:
            usuario_a=input("Hola, por favor digite su usuario de ingreso.:")
            clave_prueba=int(input("Digite su clave.:"))
            usuario_1="Frank"
            usuario_2="Gabo"
            usuario_3="Justin"
            usuario_4="Landon"
            clave=123
            if (usuario_a==usuario_1 and clave_prueba==clave):
                              print("Bienvenido.",usuario_1)
                              menu_opciones()
                              break
            elif (usuario_a==usuario_2 and clave_prueba==clave):
                             print("Bienvenido.",usuario_2)
                             menu_opciones()
                             break
            elif (usuario_a==usuario_3 and clave_prueba==clave):
                             print("Bienvenido.",usuario_3)
                             menu_opciones()
                             break
            elif (usuario_a==usuario_4 and clave_prueba==clave):
                             print("Bienvenido.",usuario_4)
                             menu_opciones()
                             break
            else:
                    ERROR=3
                    while True:
                        print(ERROR)
                        ERROR-=1
                        print(f"Intentos restantes.:{ERROR}")
                        print("Digite el usuario y clave correcta.")
                        usuario_a=input("Hola, por favor digite su usuario de ingreso.:")
                        clave_prueba=int(input("Digite su clave.:"))
                        if ERROR>1:
                            if usuario_a==usuario_1 and clave_prueba==clave or usuario_a==usuario_2 and clave_prueba==clave or usuario_a==usuario_3 and clave_prueba==clave or usuario_a==usuario_4 and clave_prueba==clave:
                                print("Bienvenido.",usuario_a)
                                menu_opciones()
                                return True
                        else:
                           print("Ha excedido el limite de intentos.")
                           return True
                    
                        
#Menu_opciones
def menu_opciones():
    registro=[]
    reservaciones=0
    hora=["8:00am","9:00am","10:00am","11:00am","12:00pm"]
    mes=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
    días_1={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31}
    días={"Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"}
    while True:
                menu=int(input("¿Qué desea realizar?: \n1)Registrar usuario. \n2)Revisar disponibilidad. \n3)Revisar informe horario de semana. \n4)Revisar cuales son las horas mas demandadas. \n5)Salida.\nOPCION:"))
                if menu==1:
                    print("Ha seleccionado registrar cliente.")
                    print("Ha seleccionado realizar una reservacion.")
                    día=input("Seleccione dia(Lunes,Martes):")
                    while día not in días:
                        print("Ingrese la fecha correcta(Lunes,Martes etc)")
                        día=input("Seleccione dia(Lunes,Martes):")
                    fecha=int(input("Seleccione fecha, ej(01,02,03):"))
                    while fecha not in días_1:
                        print("Digite la fecha correcta(01-31), etc")
                        fecha=int(input("Seleccione fecha, ej(01,02,03):")) 
                    sm=input("Seleccione mes, ej (Enero, Febrero):")
                    while sm not in mes:
                        print("Digite el mes correcto")
                        sm=input("Seleccione mes, ej (Enero, Febrero):")
                    h=input("Seleccione la hora, ej(8:00am):")
                    while h not in hora:
                        print("Digite la hora correcta(8:00am-12:00pm")
                        h=input("Seleccione la hora, ej(8:00am):")
                              
                    if día in días and fecha in días_1 and sm in mes and h in hora:
                                print("Ha seleccionado día:",día)
                                print("La fecha es:",fecha)
                                print("El mes seleccionado es",sm)
                                print("La hora seleccionada es",h)
                                while día in registro and fecha in registro and sm in registro and h in registro:
                                    print("Horario ocupado, por favor seleccione otro")
                                    dia=input("Seleccione dia(Lunes,Martes):")
                                    while día not in días:
                                        print("Ingrese la fecha correcta(Lunes,Martes etc)")
                                        día=input("Seleccione dia(Lunes,Martes):")
                                    fecha=int(input("Seleccione fecha, ej(01,02,03):"))
                                    while fecha not in días_1:
                                        print("Digite la fecha correcta(01-31), etc")
                                        fecha=int(input("Seleccione fecha, ej(01,02,03):")) 
                                    sm=input("Seleccione mes, ej (Enero, Febrero):")
                                    while sm not in mes:
                                        print("Digite el mes correcto")
                                        sm=input("Seleccione mes, ej (Enero, Febrero):")
                                    h=input("Seleccione la hora, ej(8:00am):")
                                    while h not in hora:
                                        print("Digite la hora correcta(8:00am-12:00pm")
                                        h=input("Seleccione la hora, ej(8:00am):")
                                    if día in días and fecha in días_1 and sm in mes and h in hora:
                                                    print("Ha seleccionado dia:",dia)
                                                    print("La fecha es:",fecha)
                                                    print("El mes seleccionado es",sm)
                                                    print("La hora seleccionada es",h)
                                    else:
                                        print("Por favor, digite el nombre tal y como se le presenta(Lunes, Martes etc):")
                                reservaciones+=1
                                registro.append(día)
                                registro.append(fecha)
                                registro.append(sm)
                                registro.append(h)
                                print("Usuarios ingresados.",registro)
                                
                elif menu==2:
                      print("Reservaciones en total:",reservaciones)
                      if registro:
                        día=input("Seleccione día(Lunes,Martes):")
                        while día not in días:
                            print("Ingrese la fecha correcta(Lunes,Martes etc)")
                            día=input("Seleccione día(Lunes,Martes):")
                        fecha=int(input("Seleccione fecha, ej(01,02,03):"))
                        while fecha not in días_1:
                            print("Digite la fecha correcta(01-31), etc")
                            fecha=int(input("Seleccione fecha, ej(01,02,03):"))
                        sm=input("Seleccione mes, ej (Enero, Febrero):")
                        while sm not in mes:
                            print("Digite el mes correcto")
                            sm=input("Seleccione mes, ej (Enero, Febrero):")
                        h=input("Seleccione la hora, ej(8:00am):")
                        while h not in hora:
                                        print("Digite la hora correcta(8:00am-12:00pm")
                                        h=input("Seleccione la hora, ej(8:00am):")
                        if día in registro and fecha in registro and sm in registro and h in registro:
                            print("Este horario esta ocupado, por favor seleccione otro.")
                            print("Reservas hasta el momento.",registro)
                            
                        else:
                            print("Este horario se encuentra disponible, reservalo antes qué se agote.")
                     
                      else:
                          print("No hay nada agregado aùn.")
                elif menu==3:
                    lunes=0
                    martes=0
                    miercoles=0
                    jueves=0
                    viernes=0
                    sabado=0
                    domingo=0
                    if registro:
                            for a in registro:
                                if a == "Lunes":
                                       lunes+=1
                                elif a=="Martes":
                                       martes+=1
                                elif a=="Miercoles":
                                       miercoles+=1
                                elif a=="Jueves":
                                       jueves+=1
                                elif a=="Viernes":
                                       viernes+=1
                                elif a=="Sabado":
                                       sabado+=1
                                elif a=="Domingo":
                                       domingo+=1
                            print(f"-------Días acumulados de la semana-----\nLunes:{lunes}\nMartes:{martes}\nMiercoles:{miercoles}\nJueves:{jueves}\nViernes:{viernes}\nSabado:{sabado}\nDomingo:{domingo}")
                    else:
                        print("No hay nada agregado aùn.")
                elif menu == 4:
                    ocho=0
                    nueve=0
                    diez=0
                    once=0
                    doce=0
                    if registro:
                        for b in registro:
                            if b == "8:00am":
                                ocho+=1
                            elif b == "9:00am":
                                nueve+=1
                            elif b == "10:00am":
                                diez+=1
                            elif b == "11:00am":
                                once+=1
                            elif b == "12:00pm":
                                doce+=1
                        print("Horas acumuladas de 8:00am:",ocho)
                        print("Horas acumuladas de 9:00am:",nueve)
                        print("Horas acumuladas de 10:00am:",diez)
                        print("Horas acumuladas de 11:00am:",once)
                        print("Horas acumuladas de 12:00pm:",doce)
                        if ocho>nueve and ocho>diez and ocho>once and ocho>doce:
                            print("La hora más demandada es 8:00am con:",ocho)
                        elif nueve>ocho and nueve>diez and nueve>once and nueve>doce:
                            print("La hora más demandada es 9:00am con:",nueve)
                        elif diez>ocho and diez>nueve and diez>once and diez>doce:
                            print("La hora más demandada es 10:00am con:",diez)
                        elif once>ocho and once>nueve and once>diez and once>doce:
                            print("La hora más demandada es 11:00am con:",once)
                        elif doce>ocho and doce>nueve and doce>diez and doce>once:
                            print("La hora más demandada es 12:00pm con:",doce)
                        else:
                            print(f"Los horarios demandados son:\n8:00am:{ocho}\n9:00am:{nueve}\n10:00am:{diez}\n11:00am:{once}\n12:00pm:{doce}")
                    else:
                        print("No hay nada agregado aùn.")
                elif menu == 5 :
                    print("SALIENDO....")
                    return True
                else:
                     print("Por favor, digite la opción correcta.")


usuarios()
