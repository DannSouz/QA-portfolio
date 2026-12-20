
import uuid
import requests

BASE_URL = "https://serverest.dev"

# ==============================================================================
# Listar usuários (GET /usuarios).
# ==============================================================================
def test_listar_usuarios_retorna_200():
    # Arrange & Act: faz um GET no endpoint /usuarios
    response = requests.get(f"{BASE_URL}/usuarios", timeout=10)
    body = response.json()

    # Assert: valida código HTTP e estrutura básica do JSON (contrato)
    assert response.status_code == 200
    assert "quantidade" in body
    assert "usuarios" in body
    assert isinstance(body["usuarios"], list)


# ==============================================================================
# Listar produtos (GET /produtos)
# ==============================================================================
def test_listar_produtos_retorna_200():
    # Arrange & Act: faz um GET no endpoint /produtos
    response = requests.get(f"{BASE_URL}/produtos", timeout=10)
    body = response.json()

    # Assert: valida código HTTP e estrutura básica do JSON (contrato)
    assert response.status_code == 200
    assert "quantidade" in body
    assert "produtos" in body
    assert isinstance(body["produtos"], list)

# ==============================================================================
# Login com credenciais inválidas (POST /login -> 401)
# ==============================================================================

def test_login_invalido_retorna_401():
    payload = {"email": "naoexiste@qa.com", "password": "errado"}
    response = requests.post(f"{BASE_URL}/login", json=payload, timeout=10)
    body = response.json()

    assert response.status_code == 401
    assert body["message"] == "Email e/ou senha inválidos"

# ==============================================================================
# Cadastrar novo usuário com sucesso (POST /usuarios -> 201)
# ==============================================================================
def test_cadastrar_usuario_valido_retorna_201():
    payload = {
        "nome": "Danna QA",
        "email": f"danna.qa.{uuid.uuid4().hex[:8]}@teste.com",
        "password": "REDDEADREDENPTION",
        "administrador": "true"
    }
    response = requests.post(f"{BASE_URL}/usuarios", json=payload, timeout=10)
    body = response.json()
    assert response.status_code == 201
    assert body["message"] == "Cadastro realizado com sucesso"
    assert "_id" in body

# ==============================================================================
# Impedir cadastro de e-mail duplicado (POST /usuarios -> 400)
# ==============================================================================
def test_cadastrar_email_duplicado_retorna_400():
    payload = {
        "nome": "Danna QA",
        "email": f"danna.qa.{uuid.uuid4().hex[:8]}@teste.com",
        "password": "REDDEADREDENPTION",
        "administrador": "true"
        }
    # Primeiro cadastro (espera 201)
    response1 = requests.post(f"{BASE_URL}/usuarios", json=payload, timeout=10)
    body1 = response1.json()
    assert response1.status_code == 201
    assert body1["message"] == "Cadastro realizado com sucesso"

    # Segundo cadastro com o mesmo e-mail (espera 400)
    response2 = requests.post(f"{BASE_URL}/usuarios", json=payload, timeout=10)
    body2 = response2.json()
    assert response2.status_code == 400
    assert body2["message"] == "Este email já está sendo usado" 
