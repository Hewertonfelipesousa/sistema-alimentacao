from flask import Blueprint, request, jsonify, current_app, make_response, send_file
import jwt
import csv
import io
import os
from datetime import datetime, time
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
from src.models.refeicao import Refeicao
from src.models.funcionario import Funcionario
from src.models.usuario_admin import UsuarioAdmin
from src.models.user import db

relatorios_bp = Blueprint('relatorios', __name__)

def gerar_pdf_relatorio(dados_relatorio, filtros):
    """Gera relatório em PDF"""
    try:
        # Criar arquivo temporário
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"relatorio_refeicoes_{timestamp}.pdf"
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        
        # Criar documento PDF
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        story = []
        
        # Estilos
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=1  # Centralizado
        )
        
        # Título
        story.append(Paragraph("Relatório de Refeições", title_style))
        story.append(Spacer(1, 12))
        
        # Informações do relatório
        info_data = [
            ['Data de Geração:', datetime.now().strftime('%d/%m/%Y %H:%M:%S')],
            ['Total de Registros:', str(len(dados_relatorio))]
        ]
        
        if filtros.get('data_inicio'):
            info_data.append(['Período Início:', filtros['data_inicio']])
        if filtros.get('data_fim'):
            info_data.append(['Período Fim:', filtros['data_fim']])
        if filtros.get('tipo_refeicao'):
            info_data.append(['Tipo de Refeição:', filtros['tipo_refeicao'].title()])
        
        info_table = Table(info_data, colWidths=[2*inch, 3*inch])
        info_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        
        story.append(info_table)
        story.append(Spacer(1, 20))
        
        # Tabela de dados
        if dados_relatorio:
            # Cabeçalhos
            headers = ['Funcionário', 'CPF', 'Refeição', 'Data', 'Hora']
            table_data = [headers]
            
            # Dados
            for registro in dados_relatorio:
                table_data.append([
                    registro['funcionario_nome'],
                    registro['funcionario_cpf'],
                    registro['tipo_refeicao'].title(),
                    registro['data'],
                    registro['hora']
                ])
            
            # Criar tabela
            table = Table(table_data, colWidths=[2*inch, 1.5*inch, 1.2*inch, 1*inch, 1*inch])
            table.setStyle(TableStyle([
                # Cabeçalho
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                
                # Dados
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                
                # Alternating row colors
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
            ]))
            
            story.append(table)
        else:
            story.append(Paragraph("Nenhum registro encontrado para os filtros especificados.", styles['Normal']))
        
        # Construir PDF
        doc.build(story)
        
        return filepath
        
    except Exception as e:
        print(f"Erro ao gerar PDF: {e}")
        return None

def verificar_token_rh(token):
    """Função auxiliar para verificar token de RH"""
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        usuario_id = payload['user_id']
        usuario = UsuarioAdmin.query.filter_by(id=usuario_id, tipo='RH').first()
        return usuario
    except:
        return None

@relatorios_bp.route('/refeicoes', methods=['GET'])
def gerar_relatorio_refeicoes():
    """Gera relatório de refeições (UC03)"""
    try:
        # Verificar autenticação
        token = request.headers.get('Authorization')
        if not token or not token.startswith('Bearer '):
            return jsonify({'error': 'Token de acesso requerido'}), 401
        
        token = token.split(' ')[1]
        usuario = verificar_token_rh(token)
        
        if not usuario:
            return jsonify({'error': 'Apenas RH pode acessar relatórios'}), 403
        
        # Parâmetros de filtro
        funcionario_id = request.args.get('funcionario_id', type=int)
        data_inicio = request.args.get('data_inicio')
        data_fim = request.args.get('data_fim')
        tipo_refeicao = request.args.get('tipo_refeicao')
        formato = request.args.get('formato', 'json')  # json, csv, pdf
        
        query = db.session.query(Refeicao, Funcionario).join(
            Funcionario, Refeicao.funcionario_id == Funcionario.id
        )
        
        # Aplicar filtros
        if funcionario_id:
            query = query.filter(Funcionario.id == funcionario_id)
        
        if data_inicio:
            try:
                data_inicio_obj = datetime.strptime(data_inicio, '%Y-%m-%d').date()
                query = query.filter(Refeicao.data_hora_registro >= data_inicio_obj)
            except ValueError:
                return jsonify({'error': 'Formato de data inválido para data_inicio'}), 400
        
        if data_fim:
            try:
                data_fim_obj = datetime.strptime(data_fim, '%Y-%m-%d').date()
                # Incluir todo o dia final
                data_fim_obj = datetime.combine(data_fim_obj, time.max)
                query = query.filter(Refeicao.data_hora_registro <= data_fim_obj)
            except ValueError:
                return jsonify({'error': 'Formato de data inválido para data_fim'}), 400
        
        if tipo_refeicao:
            query = query.filter(Refeicao.tipo_refeicao == tipo_refeicao)
        
        resultados = query.order_by(Refeicao.data_hora_registro.desc()).all()
        
        # Preparar dados do relatório
        relatorio_data = []
        for refeicao, funcionario in resultados:
            relatorio_data.append({
                'funcionario_id': funcionario.id,
                'funcionario_nome': funcionario.nome,
                'funcionario_cpf': funcionario.cpf,
                'tipo_refeicao': refeicao.tipo_refeicao,
                'data_hora_registro': refeicao.data_hora_registro.isoformat(),
                'data': refeicao.data_hora_registro.strftime('%d/%m/%Y'),
                'hora': refeicao.data_hora_registro.strftime('%H:%M:%S')
            })
        
        # Gerar resposta baseada no formato
        if formato == 'csv':
            # Gerar CSV
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Cabeçalho
            writer.writerow(['Funcionário', 'CPF', 'Refeição', 'Data', 'Hora'])
            
            # Dados
            for registro in relatorio_data:
                writer.writerow([
                    registro['funcionario_nome'],
                    registro['funcionario_cpf'],
                    registro['tipo_refeicao'],
                    registro['data'],
                    registro['hora']
                ])
            
            response = make_response(output.getvalue())
            response.headers['Content-Type'] = 'text/csv'
            response.headers['Content-Disposition'] = f'attachment; filename=relatorio_refeicoes_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
            return response
            
        elif formato == 'pdf':
            # Gerar PDF
            filtros_aplicados = {
                'data_inicio': data_inicio,
                'data_fim': data_fim,
                'tipo_refeicao': tipo_refeicao
            }
            
            pdf_path = gerar_pdf_relatorio(relatorio_data, filtros_aplicados)
            
            if pdf_path and os.path.exists(pdf_path):
                return send_file(
                    pdf_path,
                    as_attachment=True,
                    download_name=f'relatorio_refeicoes_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf',
                    mimetype='application/pdf'
                )
            else:
                return jsonify({'error': 'Erro ao gerar PDF'}), 500
        
        else:
            # Retornar JSON (padrão)
            return jsonify({
                'relatorio': relatorio_data,
                'total_registros': len(relatorio_data),
                'filtros_aplicados': {
                    'funcionario_id': funcionario_id,
                    'data_inicio': data_inicio,
                    'data_fim': data_fim,
                    'tipo_refeicao': tipo_refeicao
                }
            })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

