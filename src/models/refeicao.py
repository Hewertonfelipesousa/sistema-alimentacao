from src.models.user import db
from datetime import datetime

class Refeicao(db.Model):
    __tablename__ = 'refeicoes'
    
    id = db.Column(db.Integer, primary_key=True)
    funcionario_id = db.Column(db.Integer, db.ForeignKey('funcionarios.id'), nullable=False)
    tipo_refeicao = db.Column(db.String(20), nullable=False)  # 'cafe', 'almoco', 'janta'
    data_hora_registro = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    imagem_capturada_path = db.Column(db.String(255), nullable=False)

    def __repr__(self):
        return f'<Refeicao {self.tipo_refeicao} - {self.funcionario_id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'funcionario_id': self.funcionario_id,
            'tipo_refeicao': self.tipo_refeicao,
            'data_hora_registro': self.data_hora_registro.isoformat() if self.data_hora_registro else None,
            'imagem_capturada_path': self.imagem_capturada_path
        }

