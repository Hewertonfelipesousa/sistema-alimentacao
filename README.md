# Sistema de Controle de Alimentação

## Visão Geral

O Sistema de Controle de Alimentação é uma aplicação web completa desenvolvida para gerenciar o controle de refeições em empresas através de reconhecimento facial. O sistema permite o cadastro de funcionários, registro automático de refeições via reconhecimento facial, geração de relatórios detalhados e configuração de horários de refeição.

## Características Principais

### Funcionalidades Implementadas

- **Reconhecimento Facial**: Sistema de identificação automática de funcionários usando OpenCV
- **Cadastro de Funcionários**: Interface completa para registro de novos funcionários com captura de imagem facial
- **Registro de Refeições**: Processo automatizado de registro via reconhecimento facial
- **Relatórios Avançados**: Geração de relatórios em formato JSON, CSV e PDF
- **Gestão de Horários**: Configuração flexível de horários para cada tipo de refeição
- **Dashboard Administrativo**: Painel com estatísticas e acesso rápido às funcionalidades
- **Autenticação Segura**: Sistema de login com diferentes níveis de acesso (RH e Operador)

### Casos de Uso Implementados

1. **UC01 - Cadastrar Funcionário**: Permite que RH e Operadores cadastrem novos funcionários no sistema
2. **UC02 - Registrar Refeição**: Funcionários registram suas refeições através de reconhecimento facial
3. **UC03 - Consultar Relatórios**: RH pode gerar e exportar relatórios detalhados das refeições

## Arquitetura do Sistema

### Backend (Flask)
- **Framework**: Flask 3.0.3
- **Banco de Dados**: SQLite com SQLAlchemy ORM
- **Reconhecimento Facial**: OpenCV 4.12.0
- **Geração de PDF**: ReportLab 4.4.3
- **Autenticação**: JWT (JSON Web Tokens)

### Frontend (React)
- **Framework**: React 19.1.0 com Vite
- **UI Components**: Shadcn/ui
- **Estilização**: Tailwind CSS
- **Roteamento**: React Router DOM
- **Captura de Imagem**: WebRTC API

### Estrutura de Diretórios

```
sistema-alimentacao/
├── src/
│   ├── main.py                 # Aplicação principal Flask
│   ├── models/                 # Modelos de dados
│   │   ├── funcionario.py
│   │   ├── refeicao.py
│   │   ├── horario_refeicao.py
│   │   └── usuario_admin.py
│   ├── routes/                 # Rotas da API
│   │   ├── auth.py
│   │   ├── funcionarios.py
│   │   ├── refeicoes.py
│   │   ├── horarios.py
│   │   └── relatorios.py
│   ├── services/               # Serviços
│   │   └── facial_recognition.py
│   ├── static/                 # Frontend React compilado
│   └── uploads/                # Arquivos enviados
├── venv/                       # Ambiente virtual Python
├── requirements.txt            # Dependências Python
└── README.md                   # Esta documentação
```

## Tecnologias Utilizadas

### Backend
- **Python 3.11**: Linguagem de programação principal
- **Flask**: Framework web minimalista e flexível
- **SQLAlchemy**: ORM para gerenciamento de banco de dados
- **OpenCV**: Biblioteca para processamento de imagens e reconhecimento facial
- **ReportLab**: Geração de documentos PDF
- **PyJWT**: Implementação de JSON Web Tokens
- **Flask-CORS**: Habilitação de CORS para integração frontend-backend

### Frontend
- **React**: Biblioteca JavaScript para construção de interfaces
- **Vite**: Build tool moderna e rápida
- **Tailwind CSS**: Framework CSS utilitário
- **Shadcn/ui**: Componentes de UI reutilizáveis
- **React Router**: Roteamento do lado do cliente
- **Lucide React**: Ícones SVG

### Banco de Dados
- **SQLite**: Banco de dados relacional leve e eficiente
- **Estrutura das Tabelas**:
  - `funcionarios`: Dados pessoais e imagens faciais
  - `refeicoes`: Registros de refeições realizadas
  - `horarios_refeicao`: Configuração de horários permitidos
  - `usuarios_admin`: Usuários administrativos (RH e Operadores)

## Regras de Negócio

### Controle de Refeições
1. Cada funcionário tem direito a 1 refeição por turno (café, almoço, jantar)
2. Sistema bloqueia registro duplicado por turno
3. Validação de horários configuráveis para cada tipo de refeição
4. Horários padrão: Café (06:00-08:00), Almoço (11:00-14:00), Jantar (18:00-20:00)

### Segurança e Autenticação
1. Autenticação obrigatória por senha para RH e Operadores
2. Senhas devem ter entre 4 e 6 dígitos
3. Imagens faciais são obrigatórias no cadastro
4. Tokens JWT com expiração para sessões seguras

### Reconhecimento Facial
1. Sistema exige imagem facial válida no cadastro
2. Validação de face única por imagem
3. Captura automática de nova imagem a cada registro
4. Armazenamento seguro das características faciais

## Próximas Seções

Este documento continua com instruções detalhadas de instalação, configuração, uso do sistema e manutenção. Consulte as seções seguintes para informações específicas sobre cada aspecto do sistema.

# sistema-alimentacao
