import random
from datetime import datetime

sucursal = random.randint(1,10)
ticket = random.randint(1000,10000)
fecha_actual = datetime.now()
nombre = input("Ingrese su nombre completo: ")
cedula = int(input("Ingrese su cedula o equivalente a este: "))
servicio = int(input("Para que servicio vas? \n----------------------------------\n 1. Servicio de caja \n 2. Servicio al cliente \n 3. Pago de impuestos \n 4. Credito hipotecario \n 5. Operaciones con tarjetas de credito \n----------------------------------\n"))



while(True):
    match servicio:
        case 1: 
            continuar = input("Desea continuar con la operacion? Si / No: ").upper()
            if continuar == "SI":
                print ("Servicio de caja")
                print (f"Id de la Sucursal: {sucursal}\nSu ticket es el: #{ticket}\nCedula: {cedula:,}\nNombre: {nombre}\nFecha y hora de la generacion: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print ("Operacion cancelada, vuelva a generar otro ticket en dado caso requiera otro servicio")
        case 2:
            continuar = input("Desea continuar con la operacion? Si / No: ").upper()
            if continuar == "SI":
                print ("Servicio al cliente")
                print (f"Id de la Sucursal: {sucursal}\nSu ticket es el: #{ticket}\nCedula: {cedula:,}\nNombre: {nombre}\nFecha y hora de la generacion: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print ("Operacion cancelada, vuelva a generar otro ticket en dado caso requiera otro servicio")
        case 3:
            continuar = input("Desea continuar con la operacion? Si / No: ").upper()
            if continuar == "SI":
                print ("Pago de impuestos")
                print (f"Id de la Sucursal: {sucursal}\nSu ticket es el: #{ticket}\nCedula: {cedula:,}\nNombre: {nombre}\nFecha y hora de la generacion: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print ("Operacion cancelada, vuelva a generar otro ticket en dado caso requiera otro servicio")
        case 4:
            continuar = input("Desea continuar con la operacion? Si / No: ").upper()
            if continuar == "SI":
                print ("Credito hipotecario")
                print (f"Id de la Sucursal: {sucursal}\nSu ticket es el: #{ticket}\nCedula: {cedula:,}\nNombre: {nombre}\nFecha y hora de la generacion: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print ("Operacion cancelada, vuelva a generar otro ticket en dado caso requiera otro servicio")
        case 5:
            continuar = input("Desea continuar con la operacion? Si / No: ").upper()
            if continuar == "SI":
                print ("Operaciones con tarjeta de credito")
                print (f"Id de la Sucursal: {sucursal}\nSu ticket es el: #{ticket}\nCedula: {cedula:,}\nNombre: {nombre}\nFecha y hora de la generacion: {fecha_actual.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print ("Operacion cancelada, vuelva a generar otro ticket en dado caso requiera otro servicio")
        case _:
            print ("Opción invalida")
    break