from app import app

def test_accueil():
    reponse = app.test_client().get("/")
    assert reponse.status_code == 200
    assert b"DevSecOps" in reponse.data

def test_health():
    reponse = app.test_client().get("/health")
    assert reponse.status_code == 200
    assert reponse.get_json() == {"status": "ok"}

def test_info():
    reponse = app.test_client().get("/api/info")
    assert reponse.status_code == 200
    assert reponse.get_json()["application"] == "mini-projet-devsecops"

def test_bonjour():
    reponse = app.test_client().get("/bonjour")
    assert reponse.status_code == 200
    assert reponse.get_json() == {"message": "bonjour"}

def test_route_inconnue():
    reponse = app.test_client().get("/inconnue")
    assert reponse.status_code == 404
