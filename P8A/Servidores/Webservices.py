from flask import Flask, request, jsonify

app = Flask(__name__)

tarjetas_mock = {}

@app.route('/registrar', methods=['POST'])
def registrar():
    data = request.get_json()
    numero_tarjeta = str(data.get('numero_tarjeta'))
    saldo = float(data.get('saldo'))
    nombre = str(data.get('nombre'))
    codigo_cvv = str(data.get('codigo_CVV'))
    
    tarjetas_mock[numero_tarjeta] = {
        "saldo": saldo,
        "nombre": nombre,
        "codigo_CVV": codigo_cvv
    }
    return jsonify({"exito": True, "mensaje": "TARJETA REGISTRADA CON EXITO"}), 200

@app.route('/pagar', methods=['POST'])
def pagar():
    data = request.get_json()
    numero_tarjeta = str(data.get('numero_tarjeta'))
    monto = float(data.get('monto'))
    nombre = str(data.get('nombre'))
    codigo_cvv = str(data.get('codigo_CVV'))

    if numero_tarjeta in tarjetas_mock:
        tarjeta = tarjetas_mock[numero_tarjeta]
        if tarjeta['saldo'] >= monto and tarjeta['nombre'] == nombre and tarjeta['codigo_CVV'] == codigo_cvv:
            tarjetas_mock[numero_tarjeta]['saldo'] -= monto
            return jsonify({"exito": True, "mensaje": "TRANSACCION EXITOSA"}), 200
            
    return jsonify({"exito": False, "mensaje": "FALLO LA TRANSACCION"}), 400

@app.route('/comprar', methods=['POST'])
def comprar():
    data = request.get_json()
    precio = float(data.get('precio'))
    numero_productos = int(data.get('numero_productos'))
    total = float(data.get('total'))

    if precio * numero_productos == total:
        return jsonify({"exito": True, "mensaje": "COMPRA EXITOSA"}), 200
    else:
        return jsonify({"exito": False, "mensaje": "FALLO LA COMPRA"}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)