USE flytau;

-- Clean start (optional, for development only)
DELETE FROM customer;

-- Reset auto-increment (optional)
ALTER TABLE customer AUTO_INCREMENT = 1;

-- Insert test customers
INSERT INTO customer (
    customer_type,
    full_name_en,
    email,
    phone
) VALUES
(
    'REGISTERED',
    'John Doe',
    'john.doe@test.com',
    '+972501234567'
),
(
    'GUEST',
    'Alice Smith',
    'alice.smith@test.com',
    '+972501111111'
),
(
    'REGISTERED',
    'Mohamed Kabha',
    'mohamed.kabha@test.com',
    '+972503333333'
);
