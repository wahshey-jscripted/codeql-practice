from flask import Blueprint, jsonify, request

from invoicetracker.db import get_invoice, search_invoices

invoices_bp = Blueprint("invoices", __name__)


@invoices_bp.route("/invoices")
def list_invoices():
    status = request.args.get("status", "open")
    rows = search_invoices(status)
    return jsonify([dict(row) for row in rows])


@invoices_bp.route("/invoices/<int:invoice_id>")
def show_invoice(invoice_id):
    row = get_invoice(invoice_id)
    if row is None:
        return jsonify({"error": "Invoice not found"}), 404
    return jsonify(dict(row))
