from flask import Blueprint, request, jsonify

from backend.services.maintenance_service import (
    create_request,
    get_all_requests,
    get_requests_by_status,
    update_request_status
)

from backend.utils.validators import (
    validate_request_data,
    validate_status
)


maintenance_bp = Blueprint("maintenance", __name__)


# POST: Create a maintenance request
@maintenance_bp.route("/requests", methods=["POST"])
def create_maintenance_request():

    data = request.get_json(silent=True)

    is_valid, error = validate_request_data(data)

    if not is_valid:
        return jsonify({"error": error}), 400

    location = data["location"].strip()
    description = data["description"].strip()

    result = create_request(location, description)

    return jsonify(result), 201


# GET: Retrieve all requests or filter by status
@maintenance_bp.route("/requests", methods=["GET"])
def retrieve_maintenance_requests():

    status = request.args.get("status")

    if status is None:
        result = get_all_requests()
    else:
        is_valid, error = validate_status(status)

        if not is_valid:
            return jsonify({"error": error}), 400

        result = get_requests_by_status(status)

    return jsonify(result), 200


# PATCH: Update request status
@maintenance_bp.route(
    "/requests/<int:request_id>/status",
    methods=["PATCH"]
)
def update_maintenance_request(request_id):

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON request body."}), 400

    status = data.get("status")

    is_valid, error = validate_status(status)

    if not is_valid:
        return jsonify({"error": error}), 400

    result = update_request_status(request_id, status)

    if result is None:
        return jsonify({"error": "Maintenance request not found."}), 404

    return jsonify(result), 200