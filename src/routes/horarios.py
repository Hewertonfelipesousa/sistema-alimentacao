from flask import Blueprint, request, jsonify, current_app
import jwt
from datetime import time
from src.models.horario_refeicao import HorarioRefeicao
from src.models.usuario_admin import UsuarioAdmin
from src.models.user import db

horarios_bp = Blueprint('horarios', __name__)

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

@horarios_bp.route('/horarios', methods=['GET'])
def obter_horarios():
    """Obter todos os horários de refeição"""
    try:
        horarios = HorarioRefeicao.query.all()
        
        return jsonify({
            'horarios': [h.to_dict() for h in horarios]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@horarios_bp.route('/horarios/<string:tipo_refeicao>', methods=['PUT'])
def atualizar_horario(tipo_refeicao):
    """Atualizar horário de uma refeição específica (apenas RH)"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario or usuario.role != 'rh':
            return jsonify({'error': 'Apenas RH pode alterar horários'}), 403
        
        # Validar tipo de refeição
        if tipo_refeicao not in ['cafe', 'almoco', 'janta']:
            return jsonify({'error': 'Tipo de refeição inválido'}), 400
        
        data = request.get_json()
        hora_inicio_str = data.get('hora_inicio')
        hora_fim_str = data.get('hora_fim')
        
        if not hora_inicio_str or not hora_fim_str:
            return jsonify({'error': 'Hora de início e fim são obrigatórias'}), 400
        
        try:
            # Converter strings para objetos time
            hora_inicio = datetime.strptime(hora_inicio_str, '%H:%M').time()
            hora_fim = datetime.strptime(hora_fim_str, '%H:%M').time()
            
            if hora_inicio >= hora_fim:
                return jsonify({'error': 'Hora de início deve ser anterior à hora de fim'}), 400
            
        except ValueError:
            return jsonify({'error': 'Formato de hora inválido. Use HH:MM'}), 400
        
        # Buscar ou criar horário
        horario = HorarioRefeicao.query.filter_by(tipo_refeicao=tipo_refeicao).first()
        
        if horario:
            horario.hora_inicio = hora_inicio
            horario.hora_fim = hora_fim
        else:
            horario = HorarioRefeicao(
                tipo_refeicao=tipo_refeicao,
                hora_inicio=hora_inicio,
                hora_fim=hora_fim
            )
            db.session.add(horario)
        
        db.session.commit()
        
        return jsonify({
            'message': f'Horário de {tipo_refeicao} atualizado com sucesso',
            'horario': horario.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

