from app import app


def test_entetes_http():
    entetes = app.test_client().get("/").headers

    assert entetes["X-Content-Type-Options"] == "nosniff"
    assert entetes["X-Frame-Options"] == "DENY"
    assert "Content-Security-Policy" in entetes
    assert "Referrer-Policy" in entetes


def test_erreur_sans_details(monkeypatch):
    def panne():
        raise RuntimeError("mot_de_passe_secret")

    monkeypatch.setitem(app.view_functions, "health", panne)

    reponse = app.test_client().get("/health")

    assert reponse.status_code == 500
    assert b"mot_de_passe_secret" not in reponse.data
    assert b"Traceback" not in reponse.data
