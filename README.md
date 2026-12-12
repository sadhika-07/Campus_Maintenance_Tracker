# Campus Maintenance Tracker

## Project Overview

Campus Maintenance Tracker is a Python-based REST API application developed using Flask and MySQL to simplify college campus maintenance complaint management. The system allows students to report maintenance issues such as broken fans, damaged desks, faulty lights, and other infrastructure problems. It provides functionality to create new maintenance requests, retrieve all complaints, filter requests based on their status, and update repair progress. MySQL is used to store complaint records permanently, while Flask handles backend operations and API requests. The application supports input validation, error handling, and data persistence to ensure reliable complaint management.

## Technologies Used
- Python
- Flask
- MySQL
- MySQL Connector
- REST API
- Postman

## Key Features
- Create maintenance requests.
- View all maintenance complaints.
- Filter complaints by status.
- Update maintenance request status.
- Input validation and error handling.
- Permanent data storage using MySQL.

## Complaint Status
- Open
- In Progress
- Resolved

## Database
- Database: campus_maintenance
- Table: maintenance_requests

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /requests | Create a maintenance request |
| GET | /requests | Retrieve all requests |
| GET | /requests?status=open | Filter requests |
| PATCH | /requests/<request_id>/status | Update request status |

## Project Objective

To replace manual complaint recording with an organized digital maintenance tracking system for college campuses.
