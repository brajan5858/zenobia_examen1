from flask import Flask, jsonify, request

app = Flask(__name__)

productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route('/')
def index():
    return 'Bienvenido al sistema de productos.'

@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestion de productos",
        "version": 1.0,
        "autor": "zenobia"
    })

@app.route('/productos', methods=['GET'])
def listar_productos():
    return jsonify(productos)

@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    for p in productos:
        if p['id'] == id:
            return jsonify(p)
    return jsonify({"error": "Producto no encontrado"}), 404

@app.route('/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()
    if not data or 'nombre' not in data or 'precio' not in data:
        return jsonify({"error": "JSON inválido. 'nombre' y 'precio' son requeridos."}), 400

    # generar nuevo id
    nuevo_id = max([p['id'] for p in productos]) + 1 if productos else 1
    nuevo_producto = {
        "id": nuevo_id,
        "nombre": data['nombre'],
        "precio": data['precio']
    }
    productos.append(nuevo_producto)
    return jsonify({"mensaje": "Producto agregado correctamente", "producto": nuevo_producto}), 201

@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    for i, p in enumerate(productos):
        if p['id'] == id:
            productos.pop(i)
            return jsonify({"mensaje": "Producto eliminado correctamente"})
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)