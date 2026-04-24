# 🚀 Apex Quality Framework - Data Integrity & API Validation

Este projeto é um framework de automação de testes focado em **Qualidade de Dados (Data Quality)** e **Integridade de Negócio**. Ele foi desenvolvido para garantir que dados críticos de sistemas de catálogo (como e-commerces e bibliotecas) mantenham sua consistência desde a entrada via API até a persistência no Banco de Dados.

## 🛠️ Tecnologias Utilizadas
- **Python 3.14**: Linguagem base com foco em performance e modernidade.
- **Pytest**: Motor de execução de testes e geração de relatórios.
- **Pydantic (V2)**: Validação estrita de contratos e tipos de dados.
- **SQLAlchemy**: ORM para auditoria e validação de banco de dados SQL.
- **SQLite**: Banco de dados relacional para testes de persistência.

## 🧠 Arquitetura do Projeto
O framework foi desenhado seguindo princípios de responsabilidade única:
- `schemas/`: Contratos de dados que bloqueiam "lixo" e dados inválidos (ex: preços negativos).
- `database/`: Camada de persistência que simula a auditoria real de dados em produção.
- `tests/`: Bateria de testes que cobrem "Caminhos Felizes" e "Testes Negativos".

## 🚦 Como rodar o projeto
1. Ative o ambiente virtual: `.\venv\Scripts\activate`
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute os testes: `python -m pytest -v -s`

## 👨‍💻 Autor
**Alex Sandro Pereira dos Santos**
*Engenheiro de QA em Transição | Especialista em Processos e Qualidade*