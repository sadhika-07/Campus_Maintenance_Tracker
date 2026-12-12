CREATE DATABASE campus_maintenance;
USE campus_maintenance;
CREATE TABLE maintenance_requests (
	request_id INT PRIMARY KEY AUTO_INCREMENT,
	location VARCHAR(100) NOT NULL,
	description VARCHAR(255) NOT NULL,
	status VARCHAR(20) NOT NULL DEFAULT 'open'
);

SHOW TABLES;

DESCRIBE maintenance_requests;

INSERT INTO maintenance_requests (location, description) VALUES('Block B, Room 204', 'Ceiling fan is not working');
INSERT INTO maintenance_requests (location, description) VALUES('Library, First Floor', 'Reading light is not working');

SELECT * FROM maintenance_requests;

UPDATE maintenance_requests
SET status = 'in_progress'
WHERE request_id = 1;

SELECT * FROM maintenance_requests;

SELECT * FROM maintenance_requests WHERE status = 'open';

UPDATE maintenance_requests
SET status = 'resolved'
WHERE request_id = 1;

SELECT * FROM maintenance_requests;