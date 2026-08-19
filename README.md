Aqui está o guia completo para o seu projeto de Conferência de NF x Pedido, detalhando o que é o Poetry, como instalá-lo, usá-lo e o arquivo README.md pronto para o seu repositório.

🧠 O que é o Poetry e por que usá-lo?
O Poetry é uma ferramenta moderna de gerenciamento de dependências e empacotamento em Python. Pense nele como uma evolução do clássico requirements.txt combinado com o pip e o virtualenv, tudo em um só lugar.

Isolamento Automático: Ele cria e gerencia o ambiente virtual (.venv) automaticamente para o seu projeto.

Resolução Inteligente de Versões: Ele possui um resolvedor de dependências robusto que evita conflitos entre pacotes (arquivo poetry.lock).

Organização: Utiliza o arquivo pyproject.toml para centralizar as configurações e bibliotecas do projeto de forma limpa.

🛠️ Como Instalar e Usar o Poetry

1. Como Baixar e Instalar o Poetry
   Abra o seu terminal (no Linux, WSL ou prompt de comando) e execute o comando de instalação oficial:

No Linux / WSL / macOS:

Bash
curl -sSL https://install.python-poetry.org | python3 -
No Windows (PowerShell):

PowerShell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
Dica: Se o terminal disser que o comando poetry não foi encontrado após a instalação, adicione o caminho dele ao seu PATH conforme indicado no final da instalação do terminal.

2. Comandos Básicos do Dia a Dia
   Na raiz do seu projeto (onde está o arquivo pyproject.toml):

Instalar as dependências do projeto:

Bash
poetry install
(Isso lê o pyproject.toml, cria a pasta .venv automaticamente e instala tudo o que o projeto precisa).

Ativar o ambiente virtual no terminal:

Bash
poetry shell
Adicionar uma nova biblioteca (ex: pandas):

Bash
poetry add pandas 3. Configurando no VS Code (Ctrl + Shift + P)
Para que o Visual Studio Code entenda que o seu editor deve usar o ambiente virtual criado pelo Poetry:

Pressione Ctrl + Shift + P (ou Cmd + Shift + P no Mac) para abrir a Paleta de Comandos.

Digite e selecione: Python: Select Interpreter.

Clique em Enter interpreter path....

Navegue até a pasta do seu projeto e selecione o executável Python dentro de .venv:

Linux / WSL / Mac: .venv/bin/python

Windows: .venv\Scripts\python.exe

📄 Arquivo README.md para o Projeto
Você pode copiar o conteúdo abaixo e salvá-lo como README.md na raiz do seu projeto:

Markdown

# 📋 Sistema de Conferência de NF x Pedido

Sistema desenvolvido em Python para automatizar a conferência e validação de Notas Fiscais (NFs) em comparação com os Pedidos de Compra/Venda, garantindo integridade de dados e agilidade operacional.

## 📁 Estrutura do Projeto

```text
.
├── .venv/                  # Ambiente virtual isolado (Poetry)
├── .vscode/                # Configurações do editor (VS Code)
├── app/                    # Código-fonte principal da aplicação
│   ├── assets/             # Recursos estáticos (imagens, logotipos)
│   ├── config/             # Configurações gerais e identidades do sistema
│   ├── excel/              # Serviços de leitura, manipulação e formatação de planilhas
│   ├── models/             # Estruturas e modelos de dados (Classes/Pydantic)
│   ├── services/           # Regras de negócio (conferência, NFs, planilhas e distribuições)
│   ├── ui/                 # Interface gráfica e componentes visuais
│   └── utils/              # Funções utilitárias (conversores e normalizadores)
├── main.py                 # Ponto de entrada (inicialização do sistema)
├── pyproject.toml          # Configurações e dependências do Poetry
├── poetry.lock             # Versões travadas das dependências
└── README.md               # Documentação do projeto
🚀 Tecnologias Utilizadas
Python

Poetry (Gerenciador de dependências e ambiente virtual)

Pandas / Openpyxl (Processamento e automação de arquivos Excel)

⚙️ Instalação e Execução
Pré-requisitos
Certifique-se de ter o Python e o Poetry instalados em sua máquina.

1. Clonar o repositório e instalar as dependências
Abra o terminal na pasta do projeto e execute:

Bash
poetry install
2. Ativar o ambiente virtual
Bash
poetry shell
3. Executar o sistema
Com o ambiente ativado, inicie a aplicação pelo arquivo principal:

Bash
poetry python main.py
```
