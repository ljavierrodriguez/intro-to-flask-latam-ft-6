from flask import Flask
from routes.main import main_bp
from routes.auth import auth_bp

app = Flask(__name__)
app.config['DEBUG'] = True

app.register_blueprint(main_bp)
app.register_blueprint(auth_bp, url_prefix='/auth')

if __name__ == '__main__':
    app.run()