import os
import time

from flask import Flask, jsonify, render_template, g, request
from prometheus_client import Counter, Histogram, start_http_server

app = Flask(__name__)

# Métriques Prometheus
REQUETES = Counter(
    "app_http_requetes",
    "Requetes HTTP",
    ["methode", "route", "code"]
)

DUREE = Histogram(
    "app_http_duree_secondes",
    "Duree des requetes",
    ["route"]
)

# Serveur de métriques
if os.getenv("METRICS_PORT"):
    start_http_server(int(os.environ["METRICS_PORT"]))


@app.before_request
def demarrer_chrono():
    g.debut = time.perf_counter()


@app.after_request
def mesurer(reponse):
    route = request.url_rule.rule if request.url_rule else "inconnue"
    DUREE.labels(route=route).observe(time.perf_counter() - g.debut)
    REQUETES.labels(request.method, route, reponse.status_code).inc()
    return reponse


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
