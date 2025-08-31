CREATE TABLE IF NOT EXISTS flights (
    id SERIAL PRIMARY KEY,
    flight_number VARCHAR(10) UNIQUE NOT NULL,
    airline VARCHAR(100) NOT NULL,
    departure_time TIMESTAMP NOT NULL,
    arrival_time TIMESTAMP,
    gate VARCHAR(10),
    status VARCHAR(20) DEFAULT 'SCHEDULED',
    origin VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS announcements (
    id SERIAL PRIMARY KEY,
    flight_id INTEGER REFERENCES flights(id) ON DELETE CASCADE,
    announcement_type VARCHAR(20) NOT NULL,
    scheduled_time TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'PENDING',
    languages TEXT[] DEFAULT ARRAY['english', 'hindi', 'local_boarding', 'local_arrival'],
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    executed_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS server_status (
    id SERIAL PRIMARY KEY,
    server_type VARCHAR(10) NOT NULL,
    is_active BOOLEAN DEFAULT FALSE,
    last_heartbeat TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert initial server status
INSERT INTO server_status (server_type, is_active) VALUES ('active', TRUE);
INSERT INTO server_status (server_type, is_active) VALUES ('passive', FALSE);

-- Sample flight data
INSERT INTO flights (flight_number, airline, departure_time, arrival_time, gate, origin, destination) VALUES
('AI101', 'Air India', '2024-12-25 10:00:00', '2024-12-25 12:30:00', 'A1', 'Delhi', 'Mumbai'),
('UK202', 'Vistara', '2024-12-25 14:00:00', '2024-12-25 16:45:00', 'B2', 'Mumbai', 'Bangalore'),
('SG303', 'SpiceJet', '2024-12-25 18:30:00', '2024-12-25 21:00:00', 'C3', 'Bangalore', 'Chennai');

