import os

from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.get("/")
def accueil():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/api/info")
def info():
    return jsonify(
        application="mini-projet-devsecops",
        version=os.getenv("APP_VERSION", "dev")
    )

@app.get("/bonjour")
def bonjour():
    return jsonify(message="bonjour")

@app.after_request
def securiser(reponse):
    reponse.headers["Content-Security-Policy"] = "default-src 'self'"
    reponse.headers["X-Content-Type-Options"] = "nosniff"
    reponse.headers["X-Frame-Options"] = "DENY"
    reponse.headers["Referrer-Policy"] = "no-referrer"
    return reponse

@app.errorhandler(404)
def introuvable(erreur):
    return jsonify(erreur="page introuvable"), 404

@app.errorhandler(500)
def erreur_interne(erreur):
    return jsonify(erreur="erreur interne"), 500


if __name__ == "__main__":
    app.run(debug=True)
