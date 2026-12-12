
from backend.services.maintenance_service import (
    create_request,
    get_all_requests,
    get_requests_by_status,
    update_request_status
)

# 1. Create a request
new_request = create_request(
    "Block B, Room 204",
    "Ceiling fan is not working"
)

print("Created request:", new_request)

# 2. Get all requests
print("All requests:", get_all_requests())

# 3. Filter open requests
print("Open requests:", get_requests_by_status("open"))

# 4. Update request status
updated_request = update_request_status(
    new_request["request_id"],
    "in_progress"
)

print("Updated request:", updated_request)