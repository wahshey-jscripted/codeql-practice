from flask import Blueprint, request
from markupsafe import escape

clients_bp = Blueprint("clients", __name__)


@clients_bp.route("/clients/search")
def search_clients():
    name = request.args.get("name", "")
    return f"<h1>Clients matching: {name}</h1>"


@clients_bp.route("/clients/hello")
def hello_client():
    name = request.args.get("name", "")
    return f"<p>Hello, {escape(name)}</p>"
