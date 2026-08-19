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
