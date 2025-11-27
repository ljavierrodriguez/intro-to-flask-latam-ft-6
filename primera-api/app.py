from flask import Flask, jsonify

app = Flask(__name__)
app.config['DEBUG'] = True

@app.route("/")
def main():
    return "Hola Mundo de Flask"

@app.route("/saludo")
def saludar():
    
    datos = {
        "mensaje": "Hola Mundo desde Flask con un json"
    }
    
    return jsonify(datos), 400

if __name__ == "__main__":
    app.run()