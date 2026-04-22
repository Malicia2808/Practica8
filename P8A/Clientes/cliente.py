import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def registrar_tarjeta(numero_tarjeta, saldo, nombre, codigo_cvv):
    url = f"{BASE_URL}/registrar"
    payload = {
        "numero_tarjeta": numero_tarjeta,
        "saldo": saldo,
        "nombre": nombre,
        "codigo_CVV": codigo_cvv
    }
    headers = {'Content-Type': 'application/json'}
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        data = response.json()
        print("\n--- RESPUESTA DEL SERVIDOR ---")
        print(data.get("mensaje"))
        print("------------------------------\n")
    except requests.exceptions.RequestException as e:
        print(f"\nError de conexion: {e}\n")

def consumir_pagar(numero_tarjeta, monto, nombre, codigo_cvv):
    url = f"{BASE_URL}/pagar"
    payload = {
        "numero_tarjeta": numero_tarjeta,
        "monto": monto,
        "nombre": nombre,
        "codigo_CVV": codigo_cvv
    }
    headers = {'Content-Type': 'application/json'}
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        data = response.json()
        print("\n--- RESPUESTA DEL SERVIDOR ---")
        print(data.get("mensaje"))
        print("------------------------------\n")
    except requests.exceptions.RequestException as e:
        print(f"\nError de conexion: {e}\n")

def consumir_comprar(id_producto, precio, numero_productos, total):
    url = f"{BASE_URL}/comprar"
    payload = {
        "id_producto": id_producto,
        "precio": precio,
        "numero_productos": numero_productos,
        "total": total
    }
    headers = {'Content-Type': 'application/json'}
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        data = response.json()
        print("\n--- RESPUESTA DEL SERVIDOR ---")
        print(data.get("mensaje"))
        print("------------------------------\n")
    except requests.exceptions.RequestException as e:
        print(f"\nError de conexion: {e}\n")

def menu():
    while True:
        print("=== SIMULADOR DE TRANSACCIONES ===")
        print("1. Registrar Tarjeta")
        print("2. Realizar un Pago")
        print("3. Realizar una Compra")
        print("4. Salir")
        
        opcion = input("Selecciona una opcion (1/2/3/4): ")
        
        if opcion == '1':
            print("\n-- DATOS DE REGISTRO --")
            tarjeta = input("Numero de tarjeta: ")
            try:
                saldo = float(input("Saldo inicial: "))
            except ValueError:
                print("Error: El saldo debe ser un numero.\n")
                continue
            nombre = input("Nombre del titular: ")
            cvv = input("Codigo CVV: ")
            registrar_tarjeta(tarjeta, saldo, nombre, cvv)

        elif opcion == '2':
            print("\n-- DATOS DE PAGO --")
            tarjeta = input("Numero de tarjeta: ")
            try:
                monto = float(input("Monto a pagar: "))
            except ValueError:
                print("Error: El monto debe ser un numero.\n")
                continue
            nombre = input("Nombre del titular: ")
            cvv = input("Codigo CVV: ")
            consumir_pagar(tarjeta, monto, nombre, cvv)
            
        elif opcion == '3':
            print("\n-- DATOS DE COMPRA --")
            id_prod = input("ID del producto: ")
            try:
                precio = float(input("Precio unitario: "))
                cantidad = int(input("Numero de productos: "))
                total = float(input("Total esperado a pagar: "))
            except ValueError:
                print("Error: Precio y Total deben ser numeros. Cantidad debe ser un entero.\n")
                continue
            consumir_comprar(id_prod, precio, cantidad, total)
            
        elif opcion == '4':
            print("\nSaliendo del simulador...")
            break
        else:
            print("\nOpcion no valida. Intenta de nuevo.\n")

if __name__ == "__main__":
    menu()