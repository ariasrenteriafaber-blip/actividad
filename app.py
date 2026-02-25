# Pedir datos
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad_mayor = int(input("Ingrese la edad del hermano mayor: "))
edad_menor = int(input("Ingrese la edad del hermano menor: "))

# Calcular diferencia
diferencia = edad_mayor - edad_menor

# Mostrar resultado (concatenado e interpolado)
print("Nombre completo: " + nombre + " " + apellido)
print(f"La diferencia de edad entre los hermanos es de {diferencia} años")