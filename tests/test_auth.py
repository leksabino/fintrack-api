import uuid

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def criar_usuario_e_logar():
    email = f"teste-{uuid.uuid4()}@teste.com"
    client.post("/users/", json={"name": "Teste", "email": email, "password": "123456"})
    res = client.post(
        "/auth/login",
        data={"username": email, "password": "123456"},
    )
    return res.json()

def test_login_devolve_access_e_refresh():
    data = criar_usuario_e_logar()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["token_type"] == "bearer"

def test_refresh_devolve_tokens_novos():
    data = criar_usuario_e_logar()
    res = client.post("/auth/refresh", json={"refresh_token": data["refresh_token"]})
    assert res.status_code == 200
    novo = res.json()
    assert "access_token" in novo
    assert "refresh_token" in novo
    res2 = client.get("/transactions/", headers={"Authorization": "Bearer " + novo["access_token"]})
    assert res2.status_code == 200

def test_refresh_com_token_errado_da_401():
    res = client.post("/auth/refresh", json={"refresh_token": "token-invalido"})
    assert res.status_code == 401