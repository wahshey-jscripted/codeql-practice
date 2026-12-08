from flask import Flask

from invoicetracker.routes.clients import clients_bp
from invoicetracker.routes.export import export_bp
from invoicetracker.routes.invoices import invoices_bp


def create_app():
    app = Flask(__name__)
    app.config["DATABASE"] = "invoices.db"
    app.register_blueprint(clients_bp)
    app.register_blueprint(invoices_bp)
    app.register_blueprint(export_bp)
    return app
