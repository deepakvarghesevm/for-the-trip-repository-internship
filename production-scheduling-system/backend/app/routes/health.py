from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    """Report that the backend HTTP service is available."""
    return jsonify(status="success", message="Backend is running"), 200
