from flask import Flask, jsonify

app = Flask(__name__)
app.config['DEBUG'] = True

@app.route('/info')
def info():
    return jsonify({
        "mensaje": "Hola",
        "status": "ok"
    })
    
if __name__ == '__main__':
    app.run()