from flask import Blueprint, request, jsonify, current_app
import base64
import os
from datetime import datetime, time
from src.models.refeicao import Refeicao
from src.models.funcionario import Funcionario
from src.models.horario_refeicao import HorarioRefeicao
from src.models.user import db
from src.services.facial_recognition import FacialRecognitionService

refeicoes_bp = Blueprint('refeicoes', __name__)

def determinar_tipo_refeicao(hora_atual):
    """Determina o tipo de refeição baseado na hora atual"""
    horarios = HorarioRefeicao.query.all()
    
    for horario in horarios:
        if horario.hora_inicio <= hora_atual <= horario.hora_fim:
            return horario.tipo_refeicao
    
    return None

def verificar_refeicao_ja_registrada(funcionario_id, tipo_refeicao, data_atual):
    """Verifica se o funcionário já registrou refeição do mesmo tipo no dia"""
    inicio_dia = datetime.combine(data_atual.date(), time.min)
    fim_dia = datetime.combine(data_atual.date(), time.max)
    
    refeicao_existente = Refeicao.query.filter(
        Refeicao.funcionario_id == funcionario_id,
        Refeicao.tipo_refeicao == tipo_refeicao,
        Refeicao.data_hora_registro >= inicio_dia,
        Refeicao.data_hora_registro <= fim_dia
    ).first()
    
    return refeicao_existente is not None

@refeicoes_bp.route('/refeicoes/registrar', methods=['POST'])
def registrar_refeicao():
    """UC02 - Registrar Refeição via reconhecimento facial"""
    try:
        data = request.get_json()
        imagem_base64 = data.get('imagem_facial')
        
        if not imagem_base64:
            return jsonify({'error': 'Imagem facial é obrigatória'}), 400
        
        # Reconhecimento facial
        facial_service = FacialRecognitionService(current_app.config['UPLOAD_FOLDER'])
        
        # Buscar todos os funcionários ativos para comparação
        funcionarios_ativos = Funcionario.query.filter_by(ativo=True).all()
        funcionarios_data = [f.to_dict() for f in funcionarios_ativos]
        
        # Realizar reconhecimento
        funcionario_reconhecido, recognition_message = facial_service.recognize_employee(
            imagem_base64, funcionarios_data
        )
        
        if not funcionario_reconhecido:
            return jsonify({'error': recognition_message}), 404
        
        funcionario_id = funcionario_reconhecido['id']
        funcionario = Funcionario.query.filter_by(id=funcionario_id, ativo=True).first()
        if not funcionario:
            return jsonify({'error': 'Funcionário não encontrado'}), 404
        
        # Verificar horário atual
        agora = datetime.now()
        hora_atual = agora.time()
        
        tipo_refeicao = determinar_tipo_refeicao(hora_atual)
        if not tipo_refeicao:
            return jsonify({'error': 'Fora do horário permitido para refeições'}), 400
        
        # Verificar se já registrou refeição do mesmo tipo hoje
        if verificar_refeicao_ja_registrada(funcionario_id, tipo_refeicao, agora):
            return jsonify({'error': f'Refeição de {tipo_refeicao} já registrada hoje'}), 400
        
        # Salvar imagem capturada
        try:
            image_data = base64.b64decode(imagem_base64.split(',')[1] if ',' in imagem_base64 else imagem_base64)
            
            timestamp = agora.strftime('%Y%m%d_%H%M%S')
            filename = f"refeicao_{funcionario_id}_{tipo_refeicao}_{timestamp}.jpg"
            image_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            
            with open(image_path, 'wb') as f:
                f.write(image_data)
            
            # Registrar refeição
            nova_refeicao = Refeicao(
                funcionario_id=funcionario_id,
                tipo_refeicao=tipo_refeicao,
                data_hora_registro=agora,
                imagem_capturada_path=filename
            )
            
            db.session.add(nova_refeicao)
            db.session.commit()
            
            return jsonify({
                'message': f'Refeição de {tipo_refeicao} registrada com sucesso',
                'refeicao': nova_refeicao.to_dict(),
                'funcionario': funcionario.to_dict()
            }), 201
            
        except Exception as e:
            return jsonify({'error': f'Erro ao processar imagem: {str(e)}'}), 400
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@refeicoes_bp.route('/refeicoes', methods=['GET'])
def listar_refeicoes():
    """Listar registros de refeições com filtros opcionais"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token de autenticação necessário'}), 401
        
        usuario = verificar_token_admin(token)
        if not usuario:
            return jsonify({'error': 'Acesso negado'}), 403
        
        # Parâmetros de filtro
        funcionario_id = request.args.get('funcionario_id', type=int)
        data_inicio = request.args.get('data_inicio')
        data_fim = request.args.get('data_fim')
        tipo_refeicao = request.args.get('tipo_refeicao')
        
        query = Refeicao.query
        
        # Aplicar filtros
        if funcionario_id:
            query = query.filter(Refeicao.funcionario_id == funcionario_id)
        
        if data_inicio:
            data_inicio_dt = datetime.strptime(data_inicio, '%Y-%m-%d')
            query = query.filter(Refeicao.data_hora_registro >= data_inicio_dt)
        
        if data_fim:
            data_fim_dt = datetime.strptime(data_fim, '%Y-%m-%d')
            query = query.filter(Refeicao.data_hora_registro <= data_fim_dt)
        
        if tipo_refeicao:
            query = query.filter(Refeicao.tipo_refeicao == tipo_refeicao)
        
        refeicoes = query.order_by(Refeicao.data_hora_registro.desc()).all()
        
        # Incluir dados do funcionário em cada refeição
        resultado = []
        for refeicao in refeicoes:
            refeicao_dict = refeicao.to_dict()
            funcionario = Funcionario.query.get(refeicao.funcionario_id)
            if funcionario:
                refeicao_dict['funcionario_nome'] = funcionario.nome
                refeicao_dict['funcionario_cpf'] = funcionario.cpf
            resultado.append(refeicao_dict)
        
        return jsonify({
            'refeicoes': resultado
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

