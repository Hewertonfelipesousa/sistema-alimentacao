# Manual do Usuário - Sistema de Controle de Alimentação

## Introdução

O Sistema de Controle de Alimentação foi desenvolvido para facilitar o gerenciamento de refeições em empresas através de tecnologia de reconhecimento facial. Este manual fornece instruções detalhadas para todos os tipos de usuários do sistema.

## Tipos de Usuários

### 1. Funcionários
- **Função**: Registrar suas próprias refeições
- **Acesso**: Tela pública de registro via reconhecimento facial
- **Não necessita login**: Sistema identifica automaticamente através da face

### 2. Operadores
- **Função**: Cadastrar novos funcionários no sistema
- **Acesso**: Área administrativa com login
- **Permissões**: Cadastro de funcionários apenas

### 3. RH (Recursos Humanos)
- **Função**: Acesso completo ao sistema
- **Acesso**: Área administrativa com login
- **Permissões**: Todas as funcionalidades (cadastro, relatórios, configurações)

## Guia para Funcionários

### Como Registrar uma Refeição

#### Passo 1: Acessar o Sistema
1. Abra o navegador e acesse o endereço do sistema
2. A tela inicial mostra "Registro de Refeição"
3. Você verá uma área preta onde aparecerá a imagem da webcam

#### Passo 2: Posicionamento para Reconhecimento
1. **Posicione-se centralmente** em frente à câmera
2. **Mantenha boa iluminação** no rosto
3. **Olhe diretamente para a câmera**
4. **Evite usar óculos escuros** ou objetos que cubram o rosto
5. **Mantenha-se a uma distância** de aproximadamente 50cm da câmera

#### Passo 3: Captura e Reconhecimento
1. Clique no botão **"Capturar e Registrar"**
2. O sistema capturará sua imagem automaticamente
3. Aguarde o processamento (pode levar alguns segundos)
4. O sistema exibirá uma das seguintes mensagens:
   - **Sucesso**: "Refeição registrada com sucesso! [Nome] - [Tipo de Refeição]"
   - **Erro**: Mensagem explicando o problema

#### Possíveis Mensagens de Erro
- **"Funcionário não reconhecido"**: Sua face não foi identificada no sistema
- **"Nenhuma face detectada"**: Posicione-se melhor em frente à câmera
- **"Registro duplicado para o turno"**: Você já registrou esta refeição hoje
- **"Fora do horário permitido"**: Não está no horário permitido para esta refeição

### Horários de Refeição

#### Horários Padrão
- **Café da Manhã**: 06:00 às 08:00
- **Almoço**: 11:00 às 14:00
- **Jantar**: 18:00 às 20:00

*Nota: Os horários podem ser alterados pelo RH conforme necessidade da empresa.*

#### Regras Importantes
1. **Uma refeição por turno**: Você só pode registrar uma refeição de cada tipo por dia
2. **Respeitar horários**: O sistema só permite registro dentro dos horários configurados
3. **Reconhecimento obrigatório**: É necessário estar cadastrado no sistema para registrar refeições

### Dicas para Melhor Reconhecimento
1. **Iluminação adequada**: Evite contraluz ou ambientes muito escuros
2. **Posição estável**: Mantenha-se parado durante a captura
3. **Expressão natural**: Não é necessário sorrir, mantenha expressão neutra
4. **Cabelo**: Evite que o cabelo cubra muito o rosto
5. **Acessórios**: Óculos de grau são aceitos, mas evite óculos escuros

## Guia para Operadores

### Acesso ao Sistema

#### Login
1. Na tela inicial, clique em **"Área Admin"**
2. Digite seu usuário e senha (fornecidos pelo RH)
3. Clique em **"Entrar"**
4. Você será direcionado ao Dashboard

### Cadastrar Funcionário (UC01)

#### Passo 1: Acessar Cadastro
1. No Dashboard, clique em **"Acessar Cadastro"**
2. Ou use o menu superior: **"Cadastrar Funcionário"**

#### Passo 2: Preencher Dados Pessoais
1. **Nome Completo**: Digite o nome completo do funcionário
2. **CPF**: Digite o CPF (será formatado automaticamente)
3. Verifique se os dados estão corretos

#### Passo 3: Capturar Foto Facial
1. Clique em **"Capturar Foto Facial"**
2. **Instrua o funcionário** a se posicionar em frente à câmera
3. Certifique-se de que:
   - O rosto está bem iluminado
   - Apenas uma pessoa aparece na imagem
   - O funcionário está olhando para a câmera
4. Clique em **"Capturar Foto"**
5. Revise a imagem capturada
6. Se necessário, clique em **"Capturar Novamente"**

#### Passo 4: Confirmar Cadastro
1. Clique em **"Confirmar Cadastro"**
2. Aguarde o processamento
3. O sistema exibirá mensagem de sucesso
4. Clique em **"Cadastrar Outro Funcionário"** se necessário

#### Possíveis Erros no Cadastro
- **"CPF já cadastrado"**: Este CPF já existe no sistema
- **"Nenhuma face detectada"**: Reposicione o funcionário
- **"Múltiplas faces detectadas"**: Apenas uma pessoa deve aparecer na foto
- **"Nome é obrigatório"**: Preencha o campo nome
- **"CPF deve ter 11 dígitos"**: Verifique se o CPF está completo

### Boas Práticas para Operadores
1. **Verificar documentos**: Sempre confirme a identidade do funcionário
2. **Qualidade da foto**: Garanta boa qualidade da imagem facial
3. **Dados corretos**: Confira nome e CPF antes de confirmar
4. **Teste imediato**: Peça para o funcionário testar o registro de refeição
5. **Orientação**: Explique ao funcionário como usar o sistema

## Guia para RH

### Funcionalidades Exclusivas do RH

#### Dashboard Administrativo
- **Estatísticas em tempo real**: Funcionários ativos, refeições do dia
- **Acesso rápido**: Botões para principais funcionalidades
- **Visão geral**: Status atual do sistema

### Gerenciar Relatórios (UC03)

#### Acessar Relatórios
1. No Dashboard, clique em **"Ver Relatórios"**
2. Ou use o menu superior: **"Relatórios"**

#### Configurar Filtros
1. **Funcionário**: Selecione um funcionário específico ou "Todos"
2. **Data Início**: Data inicial do período (opcional)
3. **Data Fim**: Data final do período (opcional)
4. **Tipo de Refeição**: Café, Almoço, Jantar ou "Todas"

#### Gerar Relatórios
1. **Visualizar na Tela**: Clique em **"Gerar Relatório"**
   - Mostra tabela com todos os registros
   - Permite análise rápida dos dados
   
2. **Exportar CSV**: Clique em **"Exportar CSV"**
   - Arquivo para análise em Excel/Planilhas
   - Contém todos os dados filtrados
   
3. **Exportar PDF**: Clique em **"Exportar PDF"**
   - Relatório formatado para impressão
   - Inclui cabeçalho com informações do relatório

#### Interpretar Relatórios
- **Funcionário**: Nome completo do funcionário
- **CPF**: Documento de identificação
- **Refeição**: Tipo de refeição registrada
- **Data**: Data do registro
- **Hora**: Horário exato do registro

### Gerenciar Horários de Refeição

#### Acessar Configuração
1. No Dashboard, clique em **"Configurar Horários"**
2. Ou use o menu superior: **"Horários"**

#### Alterar Horários
1. **Selecione o tipo de refeição**: Café, Almoço ou Jantar
2. **Hora de Início**: Defina quando inicia o período
3. **Hora de Fim**: Defina quando termina o período
4. **Validação**: Sistema verifica se início é menor que fim
5. **Salvar**: Clique em **"Salvar"** para confirmar

#### Visualizar Horários Atuais
- A tela mostra os horários configurados para cada refeição
- Funcionários podem ver os horários na tela de registro
- Alterações são aplicadas imediatamente

### Análise de Dados

#### Estatísticas do Dashboard
- **Funcionários Ativos**: Total de funcionários cadastrados
- **Refeições Hoje**: Registros do dia atual
- **Por Tipo**: Distribuição por café, almoço e jantar

#### Relatórios Avançados
1. **Análise por Período**: Use filtros de data para períodos específicos
2. **Análise por Funcionário**: Acompanhe padrões individuais
3. **Análise por Refeição**: Identifique preferências e padrões
4. **Tendências**: Compare diferentes períodos

### Manutenção do Sistema

#### Gerenciamento de Usuários
- Altere senhas regularmente
- Crie novos operadores conforme necessário
- Monitore acessos ao sistema

#### Backup de Dados
- Exporte relatórios regularmente
- Mantenha backup do banco de dados
- Documente configurações importantes

#### Monitoramento
- Verifique funcionamento da webcam
- Teste reconhecimento facial periodicamente
- Monitore espaço em disco para imagens

## Solução de Problemas Comuns

### Problemas de Reconhecimento Facial

#### "Funcionário não reconhecido"
**Possíveis causas:**
- Funcionário não cadastrado no sistema
- Mudança significativa na aparência (barba, óculos, etc.)
- Qualidade ruim da imagem de cadastro
- Iluminação inadequada

**Soluções:**
1. Verificar se o funcionário está cadastrado
2. Recadastrar com nova foto se necessário
3. Melhorar iluminação do ambiente
4. Orientar sobre posicionamento correto

#### "Nenhuma face detectada"
**Possíveis causas:**
- Posicionamento inadequado
- Iluminação muito baixa
- Webcam com problema
- Rosto parcialmente coberto

**Soluções:**
1. Reposicionar em frente à câmera
2. Melhorar iluminação
3. Testar webcam em outro aplicativo
4. Remover objetos que cubram o rosto

### Problemas de Sistema

#### Sistema lento
**Possíveis causas:**
- Muitas imagens armazenadas
- Computador com pouca memória
- Conexão de rede lenta

**Soluções:**
1. Limpar arquivos temporários
2. Reiniciar aplicação
3. Verificar recursos do sistema
4. Otimizar banco de dados

#### Erro de login
**Possíveis causas:**
- Senha incorreta
- Usuário não existe
- Sessão expirada

**Soluções:**
1. Verificar credenciais
2. Contatar administrador para reset de senha
3. Fazer logout e login novamente

## Melhores Práticas

### Para Funcionários
1. **Regularidade**: Registre refeições sempre nos mesmos horários
2. **Posicionamento**: Mantenha posição consistente na câmera
3. **Aparência**: Evite mudanças drásticas na aparência
4. **Paciência**: Aguarde o processamento completo

### Para Operadores
1. **Qualidade**: Priorize qualidade das fotos de cadastro
2. **Verificação**: Sempre teste o cadastro imediatamente
3. **Orientação**: Explique o funcionamento para novos funcionários
4. **Documentação**: Mantenha registro dos cadastros realizados

### Para RH
1. **Monitoramento**: Acompanhe relatórios regularmente
2. **Backup**: Mantenha backups dos dados importantes
3. **Treinamento**: Treine operadores adequadamente
4. **Manutenção**: Realize manutenção preventiva do sistema

## Suporte Técnico

### Informações para Contato
- **Documentação**: Consulte README.md e INSTALACAO.md
- **Logs**: Verifique logs do sistema para erros detalhados
- **Versão**: Mantenha registro da versão instalada

### Informações Úteis para Suporte
1. **Versão do sistema operacional**
2. **Versão do navegador utilizado**
3. **Modelo da webcam**
4. **Mensagem de erro completa**
5. **Passos para reproduzir o problema**

Este manual deve ser mantido atualizado conforme novas funcionalidades são adicionadas ao sistema.

