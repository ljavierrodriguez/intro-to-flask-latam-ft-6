from flask import Flask, jsonify, request

app = Flask(__name__)
app.config['DEBUG'] = True

# Query Params
@app.route('/sumar')
def sumar():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    
    return jsonify({
        "resultado": (a + b)
    })
    
# JSON 
@app.route("/restar", methods=['POST'])
def restar():
    a = request.json.get("a")
    b = request.json.get("b")
    
    return jsonify({
        "resultado": (a - b)
    })
    
# Formulario
@app.route('/multiplicar', methods=['POST'])
def multiplicar():
    a = int(request.form.get("a"))
    b = int(request.form.get("b"))
    
    return jsonify({
        "resultado": (a * b)
    })
    
# Parametro
@app.route('/saludo/<name>')
def saludar(name):
    
    return jsonify({
        "mensaje": f"Hola, {name}"
    })
    
    
if __name__ == '__main__':
    app.run()