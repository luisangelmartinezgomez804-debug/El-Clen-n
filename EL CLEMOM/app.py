from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# --- Lista de productos ---
productos = [                       
    {"nombre": "Huevos al gusto", "precio": 12000, "imagen": "IMG/huevosrevueltos.jpeg"},
    {"nombre": "Arepa con queso", "precio": 10000, "imagen": "IMG/arepa con queso.jpeg"},
    {"nombre": "Arepa con huevos revueltos", "precio": 12000, "imagen": "IMG/arepaconhuevosrevueltos.jpeg"},
    {"nombre": "Bandeja de cóctel de camarones", "precio": 30000, "imagen": "IMG/bandejadecocteldecamarones.jpeg"},
    {"nombre": "Bocadodemar", "precio": 20000, "imagen": "IMG/bocadodemar.jpeg"},
    {"nombre": "Camarón Piñero", "precio": 35000, "imagen": "IMG/camaron piñero.png"},
    {"nombre": "Camarones Alo Clemón", "precio": 35000, "imagen": "IMG/camaronesaloclemon.jpeg"},
    {"nombre": "Camarones de la casa", "precio": 36000, "imagen": "IMG/camaronesdelacasa.jpeg"},
    {"nombre": "Camarones semiapanados", "precio": 34000, "imagen": "IMG/camaronessemiapanados.jpeg"},
    {"nombre": "Cangrejo al mano", "precio": 40000, "imagen": "IMG/cangrejo-mano.jpeg"},
    {"nombre": "Chorizo", "precio": 10000, "imagen": "IMG/chorizo.png"},
    {"nombre": "Coctel de camarones", "precio": 28000, "imagen": "IMG/cocteldecamarones.jpeg"},
    {"nombre": "Hamburguesa especial", "precio": 18000, "imagen": "IMG/hammurguesa.jpeg"},
    {"nombre": "Langosta", "precio": 45000, "imagen": "IMG/langosta.png"},
    {"nombre": "Limonada especial", "precio": 10000, "imagen": "IMG/limonadaespecial.jpeg"},
    {"nombre": "Piñacolada", "precio": 25000, "imagen": "IMG/piñacolada.jpeg"}
]

# --- Carrito ---
carrito = []

@app.route('/')
def menu():
    html = '''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Menú El Clemón</title>
        <style>
            body { font-family: Arial, sans-serif; background: #111; color: white; text-align: center; margin: 0; }
            h1 { margin: 20px 0; }
            .contenedor { display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; padding: 20px; max-width: 1200px; margin: 0 auto; }
            .producto { background: #222; border-radius: 15px; width: 220px; padding: 15px; box-shadow: 0 3px 10px rgba(0,0,0,0.3); transition: transform 0.2s ease; }
            .producto:hover { transform: scale(1.05); }
            .producto img { width: 100%; height: 150px; border-radius: 10px; object-fit: cover; }
            h3 { margin: 10px 0 5px; }
            p { color: #ccc; }
            button { background: #ffcc00; color: black; border: none; padding: 8px 12px; border-radius: 5px; cursor: pointer; font-weight: bold; }
            button:hover { background: #e6b800; }
            a { color: yellow; text-decoration: none; font-weight: bold; display: block; margin: 20px 0; }
        </style>
    </head>
    <body>
        <h1>Menú El Clemón</h1>
        <div class="contenedor">
            {% for p in productos %}
            <div class="producto">
                <img src="{{ p['imagen'] }}" alt="{{ p['nombre'] }}">
                <h3>{{ p['nombre'] }}</h3>
                <p>${{ "{:,.0f}".format(p['precio']) }}</p>
                <form action="/agregar" method="post">
                    <input type="hidden" name="nombre" value="{{ p['nombre'] }}">
                    <input type="hidden" name="precio" value="{{ p['precio'] }}">
                    <button type="submit">Añadir 🛒</button>
                </form>
            </div>
            {% endfor %}
        </div>
        <a href="/carrito">Ver carrito 🧺</a>
    </body>
    </html>
    '''
    return render_template_string(html, productos=productos)

@app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    precio = int(request.form['precio'])
    carrito.append({'nombre': nombre, 'precio': precio})
    return redirect(url_for('menu'))

@app.route('/carrito')
def ver_carrito():
    total = sum(p['precio'] for p in carrito)
    html = '''
    <html><head><meta charset="UTF-8">
    <style>
        body { font-family: Arial; background: #111; color: white; text-align: center; }
        table { margin: auto; width: 60%; border-collapse: collapse; background: #222; border-radius: 10px; }
        th, td { border: 1px solid #444; padding: 10px; }
        th { background: #333; }
        a, button { color: yellow; text-decoration: none; display: inline-block; margin-top: 20px; background: none; border: none; font-size: 16px; cursor: pointer; }
        button { background: #ffcc00; color: black; padding: 10px 20px; border-radius: 8px; font-weight: bold; }
        button:hover { background: #e6b800; }
    </style></head>
    <body>
        <h1>🛍️ Carrito</h1>
        <table>
            <tr><th>Producto</th><th>Precio</th></tr>
            {% for item in carrito %}
            <tr><td>{{ item['nombre'] }}</td><td>${{ "{:,.0f}".format(item['precio']) }}</td></tr>
            {% endfor %}
            <tr><th>Total</th><th>${{ "{:,.0f}".format(total) }}</th></tr>
        </table>
        <br>
        <form action="/comprar" method="post">
            <button type="submit">Comprar 🛒</button>
        </form>
        <a href="/">⬅ Volver al menú</a>
    </body></html>
    '''
    return render_template_string(html, carrito=carrito, total=total)

@app.route('/comprar', methods=['POST'])
def comprar():
    global carrito
    carrito.clear()  # ✅ Limpia el carrito después de comprar
    html = '''
    <html><head><meta charset="UTF-8">
    <style>
        body { font-family: Arial; background: #111; color: white; text-align: center; margin-top: 100px; }
        h1 { color: #ffcc00; }
        a { color: yellow; text-decoration: none; display: block; margin-top: 20px; }
    </style></head>
    <body>
        <h1>✅ Perfecto, le avisaremos cuando sus comidas estén listas 🍽️</h1>
        <a href="/">Volver al menú principal</a>
    </body></html>
    '''
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)
