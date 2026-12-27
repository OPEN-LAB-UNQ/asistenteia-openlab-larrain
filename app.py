import os
import secrets
from flask import Flask

# === Importación de Blueprints necesarios ===
from foro import foro_bp
from curso import curso_bp

# === Inicialización ===
app = Flask(__name__, static_folder='static', static_url_path='/static')
# La clave no va en el código: se toma de SECRET_KEY (.env) y, si falta, se genera una al arrancar.
app.secret_key = os.getenv('SECRET_KEY') or secrets.token_hex(32)

# === Registro de Blueprints activos ===
app.register_blueprint(foro_bp, url_prefix='/foro')
app.register_blueprint(curso_bp, url_prefix='/curso')

# === Export para Gunicorn ===
application = app

# === Modo local (debug) con host 0.0.0.0 para acceso externo ===
if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
