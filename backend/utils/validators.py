
ALLOWED_STATUSES = {"open", "in_progress", "resolved"}


def validate_request_data(data):
    """Validate location and description."""

    if not isinstance(data, dict):
        return False, "Request body must be a JSON object."

    location = data.get("location")
    description = data.get("description")

    if not isinstance(location, str) or not location.strip():
        return False, "Location is required and must be text."

    if not isinstance(description, str) or not description.strip():
        return False, "Description is required and must be text."

    if len(location) > 100:
        return False, "Location must not exceed 100 characters."

    if len(description) > 255:
        return False, "Description must not exceed 255 characters."

    return True, None


def validate_status(status):
    """Validate maintenance request status."""

    if not isinstance(status, str):
        return False, "Status must be text."

    if status not in ALLOWED_STATUSES:
        return False, "Invalid status. Allowed: open, in_progress, resolved."

    return True, None