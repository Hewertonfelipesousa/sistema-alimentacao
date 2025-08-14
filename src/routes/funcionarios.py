from flask import Blueprint, request, jsonify, current_app
import jwt
import os
import base64
from datetime import datetime
from src.models.funcionario import Funcionario
from src.models.usuario_admin import UsuarioAdmin
from src.models.user import db
from src.services.facial_recognition import FacialRecognitionService

funcionarios_bp = Blueprint('funcionarios', __name__)

def verificar_token_admin(token):
    """Função auxiliar para verificar token de admin"""
    try:
        if token.startswith('Bearer '):
            token = token[7:]
        
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        usuario = UsuarioAdmin.query.filter_by(id=payload['user_id'], ativo=True).first()
        
        if not usuario:
            return None
        
        return usuario
    except:
        return None

@funcionarios_bp.route('/funcionarios', methods=['POST'])
def cadastrar_funcionario():
    """UC01 - Cadastrar Funcionário"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario or usuario.role not in ['rh', 'operador']:
            return jsonify({'error': 'Acesso negado'}), 403
        
        data = request.get_json()
        nome = data.get('nome')
        cpf = data.get('cpf')
        imagem_base64 = data.get('imagem_facial')
        
        # Validações
        if not nome or not cpf or not imagem_base64:
            return jsonify({'error': 'Nome, CPF e imagem facial são obrigatórios'}), 400
        
        # Verificar se CPF já existe
        funcionario_existente = Funcionario.query.filter_by(cpf=cpf).first()
        if funcionario_existente:
            return jsonify({'error': 'CPF já cadastrado'}), 400
        
        # Validar imagem facial
        facial_service = FacialRecognitionService(current_app.config['UPLOAD_FOLDER'])
        is_valid, validation_message = facial_service.validate_face_image(imagem_base64)
        
        if not is_valid:
            return jsonify({'error': f'Imagem facial inválida: {validation_message}'}), 400
        
        # Salvar imagem facial
        try:
            # Decodificar base64
            image_data = base64.b64decode(imagem_base64.split(',')[1] if ',' in imagem_base64 else imagem_base64)
            
            # Gerar nome único para a imagem
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"funcionario_{cpf}_{timestamp}.jpg"
            image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            
            # Salvar arquivo
            with open(image_path, 'wb') as f:
                f.write(image_data)
            
            # Criar funcionário
            novo_funcionario = Funcionario(
                nome=nome,
                cpf=cpf,
                imagem_facial_path=filename  # Salvar apenas o nome do arquivo
            )
            
            db.session.add(novo_funcionario)
            db.session.commit()
            
            return jsonify({
                'message': 'Funcionário cadastrado com sucesso',
                'funcionario': novo_funcionario.to_dict()
            }), 201
            
        except Exception as e:
            return jsonify({'error': f'Erro ao processar imagem: {str(e)}'}), 400
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@funcionarios_bp.route('/funcionarios', methods=['GET'])
def listar_funcionarios():
    """Listar todos os funcionários"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario:
            return jsonify({'error': 'Acesso negado'}), 403
        
        funcionarios = Funcionario.query.filter_by(ativo=True).all()
        
        return jsonify({
            'funcionarios': [f.to_dict() for f in funcionarios]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@funcionarios_bp.route('/funcionarios/<int:funcionario_id>', methods=['GET'])
def obter_funcionario(funcionario_id):
    """Obter detalhes de um funcionário específico"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario:
            return jsonify({'error': 'Acesso negado'}), 403
        
        funcionario = Funcionario.query.filter_by(id=funcionario_id, ativo=True).first()
        if not funcionario:
            return jsonify({'error': 'Funcionário não encontrado'}), 404
        
        return jsonify({
            'funcionario': funcionario.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@funcionarios_bp.route('/funcionarios/<int:funcionario_id>', methods=['PUT'])
def atualizar_funcionario(funcionario_id):
    """Atualizar dados de um funcionário"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario or usuario.role not in ['rh', 'operador']:
            return jsonify({'error': 'Acesso negado'}), 403
        
        funcionario = Funcionario.query.filter_by(id=funcionario_id, ativo=True).first()
        if not funcionario:
            return jsonify({'error': 'Funcionário não encontrado'}), 404
        
        data = request.get_json()
        
        # Atualizar campos se fornecidos
        if 'nome' in data:
            funcionario.nome = data['nome']
        
        if 'cpf' in data:
            # Verificar se o novo CPF não está em uso por outro funcionário
            outro_funcionario = Funcionario.query.filter_by(cpf=data['cpf']).first()
            if outro_funcionario and outro_funcionario.id != funcionario_id:
                return jsonify({'error': 'CPF já está em uso por outro funcionário'}), 400
            funcionario.cpf = data['cpf']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Funcionário atualizado com sucesso',
            'funcionario': funcionario.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@funcionarios_bp.route('/funcionarios/<int:funcionario_id>', methods=['DELETE'])
def desativar_funcionario(funcionario_id):
    """Desativar um funcionário"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario or usuario.role != 'rh':  # Apenas RH pode desativar
            return jsonify({'error': 'Acesso negado'}), 403
        
        funcionario = Funcionario.query.filter_by(id=funcionario_id, ativo=True).first()
        if not funcionario:
            return jsonify({'error': 'Funcionário não encontrado'}), 404
        
        funcionario.ativo = False
        db.session.commit()
        
        return jsonify({
            'message': 'Funcionário desativado com sucesso'
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

