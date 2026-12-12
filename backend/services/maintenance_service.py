from backend.config import get_db_connection


def create_request(location, description):
    """Insert a new maintenance request into MySQL."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            INSERT INTO maintenance_requests (location, description)
            VALUES (%s, %s)
        """

        cursor.execute(query, (location, description))
        connection.commit()

        request_id = cursor.lastrowid

        cursor.execute(
            "SELECT * FROM maintenance_requests WHERE request_id = %s",
            (request_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


def get_all_requests():
    """Retrieve all maintenance requests."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM maintenance_requests")
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def get_requests_by_status(status):
    """Retrieve requests filtered by status."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM maintenance_requests
            WHERE status = %s
        """

        cursor.execute(query, (status,))
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


def update_request_status(request_id, status):
    """Update the status of an existing maintenance request."""

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            UPDATE maintenance_requests
            SET status = %s
            WHERE request_id = %s
        """

        cursor.execute(query, (status, request_id))
        connection.commit()

        if cursor.rowcount == 0:
            return None

        cursor.execute(
            "SELECT * FROM maintenance_requests WHERE request_id = %s",
            (request_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()