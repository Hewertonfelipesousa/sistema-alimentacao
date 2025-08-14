from src.models.user import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class UsuarioAdmin(db.Model):
    __tablename__ = 'usuarios_admin'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'rh', 'operador'
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    data_criacao = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f'<UsuarioAdmin {self.username} - {self.role}>'

    def set_password(self, password):
        """Define a senha do usuário com hash"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verifica se a senha está correta"""
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'role': self.role,
            'ativo': self.ativo,
            'data_criacao': self.data_criacao.isoformat() if self.data_criacao else None
        }

    @staticmethod
    def criar_usuario_padrao():
        """Cria usuários padrão se não existirem"""
        usuarios_padrao = [
            {'username': 'admin_rh', 'password': '1234', 'role': 'rh'},
            {'username': 'operador1', 'password': '5678', 'role': 'operador'}
        ]
        
        for user_data in usuarios_padrao:
            usuario_existente = UsuarioAdmin.query.filter_by(username=user_data['username']).first()
            if not usuario_existente:
                novo_usuario = UsuarioAdmin(
                    username=user_data['username'],
                    role=user_data['role']
                )
                novo_usuario.set_password(user_data['password'])
                db.session.add(novo_usuario)
        
        db.session.commit()

