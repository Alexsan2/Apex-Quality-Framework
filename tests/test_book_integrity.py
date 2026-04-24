import pytest
from schemas.book_schema import BookSchema
from database.db_handler import init_db

# Antes de começar, ele prepara o banco de dados
def setup_module(module):
    init_db()

def test_validar_integridade_do_livro():
    # Dados que simulamos vir de uma API
    dados_api = {
        "titulo": "Automação de Elite",
        "autor": "Alex Sandro",
        "preco": 89.90,
        "isbn": "123-456-789"
    }
    
    # Validação 1: O dado respeita o contrato (Data Quality)?
    livro_validado = BookSchema(**dados_api)
    assert livro_validado.titulo == "Automação de Elite"
    
    print("\n✅ Sucesso: O contrato de dados está íntegro!")

def test_erro_preco_invalido():
    # Aqui testamos o comportamento de erro (Negative Testing)
    dados_invalidos = {
        "titulo": "Livro Grátis",
        "autor": "Tester",
        "preco": -10.0,  # Preço negativo deve falhar
        "isbn": "000-000-000"
    }
    
    with pytest.raises(Exception):
        BookSchema(**dados_invalidos)
    
    print("✅ Sucesso: O sistema bloqueou um preço negativo corretamente!")