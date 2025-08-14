from src.models.user import db
from datetime import time

class HorarioRefeicao(db.Model):
    __tablename__ = 'horarios_refeicao'
    
    id = db.Column(db.Integer, primary_key=True)
    tipo_refeicao = db.Column(db.String(20), unique=True, nullable=False)  # 'cafe', 'almoco', 'janta'
    hora_inicio = db.Column(db.Time, nullable=False)
    hora_fim = db.Column(db.Time, nullable=False)

    def __repr__(self):
        return f'<HorarioRefeicao {self.tipo_refeicao}: {self.hora_inicio} - {self.hora_fim}>'

    def to_dict(self):
        return {
            'id': self.id,
            'tipo_refeicao': self.tipo_refeicao,
            'hora_inicio': self.hora_inicio.strftime('%H:%M') if self.hora_inicio else None,
            'hora_fim': self.hora_fim.strftime('%H:%M') if self.hora_fim else None
        }

    @staticmethod
    def inicializar_horarios_padrao():
        """Inicializa os horários padrão de refeição se não existirem"""
        horarios_padrao = [
            {'tipo_refeicao': 'cafe', 'hora_inicio': time(6, 0), 'hora_fim': time(8, 0)},
            {'tipo_refeicao': 'almoco', 'hora_inicio': time(11, 0), 'hora_fim': time(14, 0)},
            {'tipo_refeicao': 'janta', 'hora_inicio': time(18, 0), 'hora_fim': time(20, 0)}
        ]
        
        for horario_data in horarios_padrao:
            horario_existente = HorarioRefeicao.query.filter_by(tipo_refeicao=horario_data['tipo_refeicao']).first()
            if not horario_existente:
                novo_horario = HorarioRefeicao(**horario_data)
                db.session.add(novo_horario)
        
        db.session.commit()

