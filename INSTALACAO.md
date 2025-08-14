# Manual de Instalação - Sistema de Controle de Alimentação

## Pré-requisitos do Sistema

### Requisitos de Hardware
- **Processador**: Intel Core i3 ou AMD equivalente (mínimo)
- **Memória RAM**: 4GB (mínimo), 8GB (recomendado)
- **Armazenamento**: 2GB de espaço livre em disco
- **Webcam**: Câmera integrada ou USB para captura de imagens faciais
- **Conexão de Rede**: Internet para instalação de dependências

### Requisitos de Software
- **Sistema Operacional**: 
  - Ubuntu 20.04+ (recomendado)
  - Windows 10+ (com WSL2)
  - macOS 10.15+
- **Python**: Versão 3.8 ou superior
- **Node.js**: Versão 16 ou superior (para desenvolvimento frontend)
- **Git**: Para clonagem do repositório

## Instalação no Ubuntu/Linux

### Passo 1: Atualização do Sistema
```bash
sudo apt update && sudo apt upgrade -y
```

### Passo 2: Instalação de Dependências do Sistema
```bash
# Instalar Python e pip
sudo apt install python3 python3-pip python3-venv -y

# Instalar dependências para OpenCV
sudo apt install cmake build-essential -y
sudo apt install libopencv-dev python3-opencv -y

# Instalar Node.js (opcional, apenas para desenvolvimento)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y
```

### Passo 3: Clonagem do Projeto
```bash
# Clonar o repositório (substitua pela URL real)
git clone <URL_DO_REPOSITORIO>
cd sistema-alimentacao
```

### Passo 4: Configuração do Ambiente Virtual Python
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Atualizar pip
pip install --upgrade pip
```

### Passo 5: Instalação das Dependências Python
```bash
# Instalar dependências do requirements.txt
pip install -r requirements.txt

# Verificar instalação
pip list
```

### Passo 6: Configuração do Banco de Dados
```bash
# O banco SQLite será criado automaticamente na primeira execução
# Criar diretórios necessários
mkdir -p src/uploads
mkdir -p src/static
```

### Passo 7: Configuração de Variáveis de Ambiente
```bash
# Criar arquivo .env (opcional)
cat > .env << EOF
FLASK_ENV=production
SECRET_KEY=sua_chave_secreta_aqui
UPLOAD_FOLDER=src/uploads
EOF
```

### Passo 8: Primeira Execução
```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar aplicação
python src/main.py
```

A aplicação estará disponível em `http://localhost:5000`

## Instalação no Windows

### Passo 1: Instalação do Python
1. Baixe Python 3.8+ do site oficial: https://python.org
2. Execute o instalador marcando "Add Python to PATH"
3. Verifique a instalação: `python --version`

### Passo 2: Instalação do Git
1. Baixe Git do site oficial: https://git-scm.com
2. Execute o instalador com configurações padrão

### Passo 3: Clonagem e Configuração
```cmd
# Abrir Command Prompt ou PowerShell
git clone <URL_DO_REPOSITORIO>
cd sistema-alimentacao

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual (Windows)
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### Passo 4: Configuração de Diretórios
```cmd
# Criar diretórios necessários
mkdir src\uploads
mkdir src\static
```

### Passo 5: Execução
```cmd
# Ativar ambiente virtual
venv\Scripts\activate

# Executar aplicação
python src\main.py
```

## Instalação no macOS

### Passo 1: Instalação do Homebrew
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Passo 2: Instalação de Dependências
```bash
# Instalar Python
brew install python

# Instalar OpenCV
brew install opencv

# Instalar Git (se necessário)
brew install git
```

### Passo 3: Configuração do Projeto
```bash
# Clonar repositório
git clone <URL_DO_REPOSITORIO>
cd sistema-alimentacao

# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### Passo 4: Execução
```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar aplicação
python src/main.py
```

## Configuração Inicial do Sistema

### Usuários Administrativos Padrão

O sistema cria automaticamente os seguintes usuários na primeira execução:

1. **Administrador RH**
   - Usuário: `admin_rh`
   - Senha: `1234`
   - Tipo: RH (acesso completo)

2. **Operador**
   - Usuário: `operador`
   - Senha: `5678`
   - Tipo: Operador (cadastro de funcionários)

### Horários Padrão de Refeição

O sistema configura automaticamente os seguintes horários:

- **Café da Manhã**: 06:00 às 08:00
- **Almoço**: 11:00 às 14:00
- **Jantar**: 18:00 às 20:00

Estes horários podem ser alterados pelo RH através da interface administrativa.

## Verificação da Instalação

### Teste de Conectividade
1. Acesse `http://localhost:5000` no navegador
2. Verifique se a tela de registro de refeição aparece
3. Clique em "Área Admin" para testar o login

### Teste de Login Administrativo
1. Use as credenciais padrão: `admin_rh` / `1234`
2. Verifique se o dashboard carrega corretamente
3. Teste o acesso às funcionalidades principais

### Teste de Webcam
1. Na tela de registro de refeição, verifique se a webcam é ativada
2. Na tela de cadastro de funcionário, teste a captura de imagem

## Solução de Problemas Comuns

### Erro: "ModuleNotFoundError: No module named 'cv2'"
```bash
# Reinstalar OpenCV
pip uninstall opencv-python
pip install opencv-python
```

### Erro: "Permission denied" no Linux
```bash
# Dar permissões corretas
chmod +x src/main.py
sudo chown -R $USER:$USER .
```

### Erro: "Port 5000 is already in use"
```bash
# Verificar processos usando a porta
sudo lsof -i :5000
# Matar processo se necessário
sudo kill -9 <PID>
```

### Webcam não funciona
1. Verifique se a webcam está conectada
2. Teste em outro aplicativo (ex: Cheese no Linux)
3. Verifique permissões do navegador para câmera

## Configuração para Produção

### Configuração de Proxy Reverso (Nginx)
```nginx
server {
    listen 80;
    server_name seu-dominio.com;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Configuração de Serviço Systemd
```ini
[Unit]
Description=Sistema de Controle de Alimentacao
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/sistema-alimentacao
Environment=PATH=/path/to/sistema-alimentacao/venv/bin
ExecStart=/path/to/sistema-alimentacao/venv/bin/python src/main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### Backup Automático
```bash
#!/bin/bash
# Script de backup diário
DATE=$(date +%Y%m%d_%H%M%S)
cp src/database.db backups/database_$DATE.db
find backups/ -name "database_*.db" -mtime +30 -delete
```

## Próximos Passos

Após a instalação bem-sucedida:

1. **Configuração Inicial**: Altere as senhas padrão dos usuários administrativos
2. **Cadastro de Funcionários**: Comece cadastrando os funcionários da empresa
3. **Configuração de Horários**: Ajuste os horários de refeição conforme necessário
4. **Treinamento**: Treine os usuários nas funcionalidades do sistema
5. **Monitoramento**: Configure logs e monitoramento para ambiente de produção

Para informações sobre uso do sistema, consulte o Manual do Usuário.

