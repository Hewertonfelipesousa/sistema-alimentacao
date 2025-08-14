from flask import Blueprint, request, jsonify
import jwt
from datetime import datetime, timedelta
from src.models.usuario_admin import UsuarioAdmin
from src.models.user import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Endpoint para login de RH e Operador"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username e password são obrigatórios'}), 400
        
        # Validar senha (4-6 dígitos)
        if not password.isdigit() or len(password) < 4 or len(password) > 6:
            return jsonify({'error': 'Senha deve ter entre 4 e 6 dígitos'}), 400
        
        # Buscar usuário
        usuario = UsuarioAdmin.query.filter_by(username=username, ativo=True).first()
        
        if not usuario or not usuario.check_password(password):
            return jsonify({'error': 'Credenciais inválidas'}), 401
        
        # Gerar token JWT
        payload = {
            'user_id': usuario.id,
            'username': usuario.username,
            'role': usuario.role,
            'exp': datetime.utcnow() + timedelta(hours=8)  # Token válido por 8 horas
        }
        
        token = jwt.encode(payload, 'asdf#FGSgvasgf$5$WGT', algorithm='HS256')
        
        return jsonify({
            'token': token,
            'user': usuario.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/verify', methods=['POST'])
def verify_token():
    """Endpoint para verificar se o token é válido"""
    try:
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token não fornecido'}), 401
        
        # Remover 'Bearer ' do token se presente
        if token.startswith('Bearer '):
            token = token[7:]
        
        payload = jwt.decode(token, 'asdf#FGSgvasgf$5$WGT', algorithms=['HS256'])
        
        # Verificar se o usuário ainda existe e está ativo
        usuario = UsuarioAdmin.query.filter_by(id=payload['user_id'], ativo=True).first()
        if not usuario:
            return jsonify({'error': 'Usuário não encontrado ou inativo'}), 401
        
        return jsonify({
            'valid': True,
            'user': usuario.to_dict()
        }), 200
        
    except jwt.ExpiredSignatureError:
        return jsonify({'error': 'Token expirado'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'error': 'Token inválido'}), 401
    except Exception as e:
        return jsonify({'error': str(e)}), 500

