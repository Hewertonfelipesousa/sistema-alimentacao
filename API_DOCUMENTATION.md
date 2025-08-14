# Documentação da API - Sistema de Controle de Alimentação

## Visão Geral

Esta documentação descreve todas as rotas da API REST do Sistema de Controle de Alimentação. A API é construída usando Flask e fornece endpoints para autenticação, gerenciamento de funcionários, registro de refeições, configuração de horários e geração de relatórios.

## Base URL
```
http://localhost:5000/api
```

## Autenticação

A API utiliza JWT (JSON Web Tokens) para autenticação. Após o login bem-sucedido, inclua o token no cabeçalho Authorization de todas as requisições protegidas.

### Formato do Token
```
Authorization: Bearer <token>
```

## Endpoints de Autenticação

### POST /api/auth/login
Realiza login de usuários administrativos (RH e Operadores).

#### Request Body
```json
{
  "usuario": "admin_rh",
  "senha": "1234"
}
```

#### Response Success (200)
```json
{
  "message": "Login realizado com sucesso",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "usuario": "admin_rh",
    "tipo": "RH"
  }
}
```

#### Response Error (401)
```json
{
  "error": "Credenciais inválidas"
}
```

### POST /api/auth/logout
Realiza logout do usuário (invalida o token).

#### Headers
```
Authorization: Bearer <token>
```

#### Response Success (200)
```json
{
  "message": "Logout realizado com sucesso"
}
```

## Endpoints de Funcionários

### GET /api/funcionarios
Lista todos os funcionários cadastrados.

#### Headers
```
Authorization: Bearer <token>
```

#### Response Success (200)
```json
{
  "funcionarios": [
    {
      "id": 1,
      "nome": "João Silva",
      "cpf": "12345678901",
      "ativo": true,
      "data_cadastro": "2025-08-13T20:30:00",
      "imagem_facial_path": "funcionario_1_20250813_203000.jpg"
    }
  ]
}
```

### POST /api/funcionarios
Cadastra um novo funcionário no sistema.

#### Headers
```
Authorization: Bearer <token>
Content-Type: application/json
```

#### Request Body
```json
{
  "nome": "Maria Santos",
  "cpf": "98765432100",
  "imagem_facial": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQ..."
}
```

#### Response Success (201)
```json
{
  "message": "Funcionário cadastrado com sucesso",
  "funcionario": {
    "id": 2,
    "nome": "Maria Santos",
    "cpf": "98765432100",
    "ativo": true,
    "data_cadastro": "2025-08-13T20:35:00"
  }
}
```

#### Response Error (400)
```json
{
  "error": "CPF já cadastrado"
}
```

### GET /api/funcionarios/{id}
Obtém detalhes de um funcionário específico.

#### Headers
```
Authorization: Bearer <token>
```

#### Response Success (200)
```json
{
  "funcionario": {
    "id": 1,
    "nome": "João Silva",
    "cpf": "12345678901",
    "ativo": true,
    "data_cadastro": "2025-08-13T20:30:00",
    "total_refeicoes": 15
  }
}
```

### PUT /api/funcionarios/{id}
Atualiza dados de um funcionário.

#### Headers
```
Authorization: Bearer <token>
Content-Type: application/json
```

#### Request Body
```json
{
  "nome": "João Silva Santos",
  "ativo": true
}
```

#### Response Success (200)
```json
{
  "message": "Funcionário atualizado com sucesso",
  "funcionario": {
    "id": 1,
    "nome": "João Silva Santos",
    "cpf": "12345678901",
    "ativo": true
  }
}
```

### DELETE /api/funcionarios/{id}
Desativa um funcionário (soft delete).

#### Headers
```
Authorization: Bearer <token>
```

#### Response Success (200)
```json
{
  "message": "Funcionário desativado com sucesso"
}
```

## Endpoints de Refeições

### POST /api/refeicoes/registrar
Registra uma refeição através de reconhecimento facial.

#### Headers
```
Content-Type: application/json
```

#### Request Body
```json
{
  "imagem_facial": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQ..."
}
```

#### Response Success (201)
```json
{
  "message": "Refeição registrada com sucesso",
  "funcionario": {
    "id": 1,
    "nome": "João Silva"
  },
  "refeicao": {
    "id": 1,
    "tipo_refeicao": "almoco",
    "data_hora_registro": "2025-08-13T12:30:00"
  }
}
```

#### Response Error (404)
```json
{
  "error": "Funcionário não reconhecido"
}
```

#### Response Error (400)
```json
{
  "error": "Registro duplicado para o turno"
}
```

### GET /api/refeicoes
Lista refeições com filtros opcionais.

#### Headers
```
Authorization: Bearer <token>
```

#### Query Parameters
- `funcionario_id` (optional): ID do funcionário
- `data_inicio` (optional): Data início (YYYY-MM-DD)
- `data_fim` (optional): Data fim (YYYY-MM-DD)
- `tipo_refeicao` (optional): cafe, almoco, janta

#### Response Success (200)
```json
{
  "refeicoes": [
    {
      "id": 1,
      "funcionario_id": 1,
      "funcionario_nome": "João Silva",
      "tipo_refeicao": "almoco",
      "data_hora_registro": "2025-08-13T12:30:00"
    }
  ],
  "total": 1
}
```

## Endpoints de Horários

### GET /api/horarios
Lista todos os horários de refeição configurados.

#### Headers
```
Authorization: Bearer <token>
```

#### Response Success (200)
```json
{
  "horarios": [
    {
      "tipo_refeicao": "cafe",
      "hora_inicio": "06:00",
      "hora_fim": "08:00"
    },
    {
      "tipo_refeicao": "almoco",
      "hora_inicio": "11:00",
      "hora_fim": "14:00"
    },
    {
      "tipo_refeicao": "janta",
      "hora_inicio": "18:00",
      "hora_fim": "20:00"
    }
  ]
}
```

### PUT /api/horarios/{tipo_refeicao}
Atualiza horário de um tipo específico de refeição.

#### Headers
```
Authorization: Bearer <token>
Content-Type: application/json
```

#### Path Parameters
- `tipo_refeicao`: cafe, almoco, ou janta

#### Request Body
```json
{
  "hora_inicio": "07:00",
  "hora_fim": "09:00"
}
```

#### Response Success (200)
```json
{
  "message": "Horário atualizado com sucesso",
  "horario": {
    "tipo_refeicao": "cafe",
    "hora_inicio": "07:00",
    "hora_fim": "09:00"
  }
}
```

#### Response Error (400)
```json
{
  "error": "Hora de início deve ser anterior à hora de fim"
}
```

## Endpoints de Relatórios

### GET /api/relatorios/refeicoes
Gera relatório de refeições com filtros e formatos diversos.

#### Headers
```
Authorization: Bearer <token>
```

#### Query Parameters
- `funcionario_id` (optional): ID do funcionário
- `data_inicio` (optional): Data início (YYYY-MM-DD)
- `data_fim` (optional): Data fim (YYYY-MM-DD)
- `tipo_refeicao` (optional): cafe, almoco, janta
- `formato` (optional): json, csv, pdf (default: json)

#### Response Success (200) - JSON
```json
{
  "relatorio": [
    {
      "funcionario_id": 1,
      "funcionario_nome": "João Silva",
      "funcionario_cpf": "12345678901",
      "tipo_refeicao": "almoco",
      "data_hora_registro": "2025-08-13T12:30:00",
      "data": "13/08/2025",
      "hora": "12:30:00"
    }
  ],
  "total_registros": 1,
  "filtros_aplicados": {
    "funcionario_id": null,
    "data_inicio": null,
    "data_fim": null,
    "tipo_refeicao": null
  }
}
```

#### Response Success (200) - CSV
```
Content-Type: text/csv
Content-Disposition: attachment; filename=relatorio_refeicoes_20250813_123000.csv

Funcionário,CPF,Refeição,Data,Hora
João Silva,12345678901,almoco,13/08/2025,12:30:00
```

#### Response Success (200) - PDF
```
Content-Type: application/pdf
Content-Disposition: attachment; filename=relatorio_refeicoes_20250813_123000.pdf

[Binary PDF content]
```

## Códigos de Status HTTP

### Códigos de Sucesso
- `200 OK`: Requisição processada com sucesso
- `201 Created`: Recurso criado com sucesso

### Códigos de Erro do Cliente
- `400 Bad Request`: Dados inválidos na requisição
- `401 Unauthorized`: Token de autenticação inválido ou ausente
- `403 Forbidden`: Usuário não tem permissão para acessar o recurso
- `404 Not Found`: Recurso não encontrado
- `409 Conflict`: Conflito com estado atual do recurso

### Códigos de Erro do Servidor
- `500 Internal Server Error`: Erro interno do servidor

## Estrutura de Erro Padrão

Todas as respostas de erro seguem o formato:

```json
{
  "error": "Descrição do erro",
  "code": "ERROR_CODE" // opcional
}
```

## Validações de Dados

### Funcionários
- **Nome**: Obrigatório, mínimo 2 caracteres
- **CPF**: Obrigatório, 11 dígitos, único no sistema
- **Imagem Facial**: Obrigatória, formato base64, deve conter exatamente uma face

### Usuários Administrativos
- **Usuário**: Obrigatório, único no sistema
- **Senha**: Obrigatória, entre 4 e 6 dígitos
- **Tipo**: RH ou Operador

### Horários
- **Hora Início**: Formato HH:MM, obrigatória
- **Hora Fim**: Formato HH:MM, obrigatória, deve ser posterior à hora início

## Limites e Restrições

### Rate Limiting
- Não implementado na versão atual
- Recomendado para ambiente de produção

### Tamanho de Arquivos
- **Imagens**: Máximo 5MB por imagem
- **Relatórios PDF**: Sem limite específico

### Concorrência
- Sistema suporta múltiplos usuários simultâneos
- Banco SQLite pode ter limitações em alta concorrência

## Exemplos de Uso

### Fluxo Completo de Cadastro
```bash
# 1. Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"usuario":"admin_rh","senha":"1234"}'

# 2. Cadastrar funcionário
curl -X POST http://localhost:5000/api/funcionarios \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"nome":"João Silva","cpf":"12345678901","imagem_facial":"data:image/jpeg;base64,..."}'

# 3. Listar funcionários
curl -X GET http://localhost:5000/api/funcionarios \
  -H "Authorization: Bearer <token>"
```

### Fluxo de Registro de Refeição
```bash
# Registrar refeição (sem autenticação)
curl -X POST http://localhost:5000/api/refeicoes/registrar \
  -H "Content-Type: application/json" \
  -d '{"imagem_facial":"data:image/jpeg;base64,..."}'
```

### Geração de Relatório
```bash
# Relatório em JSON
curl -X GET "http://localhost:5000/api/relatorios/refeicoes?data_inicio=2025-08-01&formato=json" \
  -H "Authorization: Bearer <token>"

# Download de relatório em PDF
curl -X GET "http://localhost:5000/api/relatorios/refeicoes?formato=pdf" \
  -H "Authorization: Bearer <token>" \
  -o relatorio.pdf
```

## Versionamento

### Versão Atual: 1.0
- Primeira versão estável da API
- Implementa todos os casos de uso especificados

### Compatibilidade
- API mantém compatibilidade com versões anteriores
- Mudanças breaking serão comunicadas com antecedência

## Monitoramento e Logs

### Logs de Sistema
- Logs são gravados no console da aplicação
- Incluem informações de erro e debug
- Recomendado configurar log rotation em produção

### Métricas Recomendadas
- Número de registros de refeição por dia
- Taxa de sucesso do reconhecimento facial
- Tempo de resposta das APIs
- Erros por endpoint

## Segurança

### Autenticação
- JWT com expiração configurável
- Senhas não são retornadas nas respostas da API

### Autorização
- RH: Acesso completo a todas as funcionalidades
- Operador: Apenas cadastro de funcionários
- Funcionários: Apenas registro de refeições (sem autenticação)

### Dados Sensíveis
- Imagens faciais são armazenadas localmente
- CPFs são armazenados sem criptografia (considerar criptografia em produção)
- Tokens JWT contêm apenas ID do usuário

### Recomendações para Produção
1. Implementar HTTPS
2. Configurar CORS adequadamente
3. Implementar rate limiting
4. Criptografar dados sensíveis
5. Configurar backup automático
6. Implementar monitoramento de segurança

Esta documentação deve ser atualizada conforme novas funcionalidades são adicionadas à API.

