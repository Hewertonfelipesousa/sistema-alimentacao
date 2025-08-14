import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models.user import db
from src.models.funcionario import Funcionario
from src.models.refeicao import Refeicao
from src.models.horario_refeicao import HorarioRefeicao
from src.models.usuario_admin import UsuarioAdmin
from src.routes.user import user_bp
from src.routes.auth import auth_bp
from src.routes.funcionarios import funcionarios_bp
from src.routes.refeicoes import refeicoes_bp
from src.routes.horarios import horarios_bp
from src.routes.relatorios import relatorios_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configurar CORS para permitir acesso do frontend
CORS(app)

# Registrar blueprints
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(funcionarios_bp, url_prefix='/api')
app.register_blueprint(refeicoes_bp, url_prefix='/api')
app.register_blueprint(horarios_bp, url_prefix='/api')
app.register_blueprint(relatorios_bp, url_prefix='/api')

# Configuração do banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Criar diretório para imagens se não existir
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'images')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

with app.app_context():
    db.create_all()
    # Inicializar dados padrão
    HorarioRefeicao.inicializar_horarios_padrao()
    UsuarioAdmin.criar_usuario_padrao()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
            return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
