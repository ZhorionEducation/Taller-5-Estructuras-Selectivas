horas_semanales = 48
salario_hora = 6471

# Calcular salario base mensual
salario_bruto = (salario_hora * horas_semanales) * 4

# Preguntar por horas extras
horas_extras = int(input("El empleado trabajo horas extras diurnas? Cuantas: "))
if horas_extras > 0:
    salario_extra = horas_extras * 8088
    salario_bruto = salario_bruto + salario_extra

# Calcular deducciones 
deduccion = salario_bruto * 0.03
funeraria = salario_bruto * 0.02
salario_neto = salario_bruto - deduccion - funeraria

# Mostrar información básica
print(f"El salario bruto del trabajador es: {salario_bruto:,}")
print(f"Las deducciones sobre el salario bruto es: {deduccion:,}")
print(f"El aporte a la funeraria es de: {funeraria:,}")

# Verificar fondo de empleados
fondo_empleados = input("El trabajador esta en el fondo de empleados? ").lower()
if fondo_empleados == "si":
    cantidad_aporte = int(input("Cuanto desea aportar el empleado? "))
    salario_neto = salario_neto - cantidad_aporte

# Verificar retención por demanda de alimentos
if salario_bruto > 3740000:
    retencion = (salario_bruto * 30) / 100
    salario_neto = salario_neto - retencion
    print(f"La retencion por demanda de alimentos es de: {retencion:,}")

print(f"El salario neto es de: {salario_neto:,.2f}")

# Verificar auxilio de transporte
if salario_bruto > 2847000:
    print(f"No tienes derecho a auxilio de transporte porque tu salario bruto es de {salario_bruto:,}")
else:
    print(f"Tienes auxilio de transporte porque tu salario bruto es de {salario_bruto:,}")