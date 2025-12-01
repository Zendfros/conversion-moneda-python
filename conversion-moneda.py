# Paso 1: Definir el valor de EUR y USD con respecto a MXN
tipo_de_cambio_eur_a_mxn = 23.7
tipo_de_cambio_usd_a_mxn = 20.7

 # Paso 2: Solicitar al usuario el tipo de conversion (EUR a MXN o USD a MXN)
tipo_conversion = input("Ingrese moneda de origen para la conversion (EUR o USD): ").upper()

# Paso 3: Solicitar al usuario el monto a convertir
monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# Paso 4: Realozar la conversion utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar resultado de conversion al usuario
# Hacemos Paso 4 y 5 juntos
if tipo_conversion == "EUR":
    resultado = monto_a_convertir*tipo_de_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a MXN es: ", resultado, "pesos mexicanos")
elif tipo_conversion == "USD":
    resultado = monto_a_convertir*tipo_de_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es: ", resultado, "pesos mexicanos")
else:
    print("Tipo de conversion invalida o no disponible, por favor colocar EUR o USD")