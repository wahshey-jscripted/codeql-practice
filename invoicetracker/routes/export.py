import os
import traceback

from flask import Blueprint, request, send_file

export_bp = Blueprint("export", __name__)

EXPORT_DIR = os.path.join(os.path.dirname(__file__), "..", "exports")


@export_bp.route("/export/csv")
def export_csv():
    try:
        month = request.args["month"]
        return build_csv(month)
    except Exception:
        return traceback.format_exc(), 500


@export_bp.route("/export/download")
def download():
    filename = request.args.get("file", "")
    return send_file(os.path.join(EXPORT_DIR, filename))


def build_csv(month):
    year, number = month.split("-")
    if not (year.isdigit() and number.isdigit()):
        raise ValueError(f"Bad month: {month}")
    return "id,client,amount,status\n", 200, {"Content-Type": "text/csv"}
