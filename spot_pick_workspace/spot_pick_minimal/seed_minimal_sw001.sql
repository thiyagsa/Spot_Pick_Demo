INSERT INTO users (id, username, password_hash, role_id, status) VALUES
('a0000000-0000-0000-0000-000000000001', 'central_admin_dir', 'mock_hash_admin', 'R-001', 'ACTIVE'),
('b0000000-0000-0000-0000-000000000002', 'tc_operator_village_1', 'mock_hash_op1', 'R-003', 'ACTIVE'),
('c0000000-0000-0000-0000-000000000003', 'tc_operator_village_2', 'mock_hash_op2', 'R-003', 'ACTIVE'),
('d0000000-0000-0000-0000-000000000004', 'suspended_operator_05', 'mock_hash_op5', 'R-003', 'SUSPENDED')
ON CONFLICT (username) DO NOTHING;

INSERT INTO trade_centers (id, trade_center_code, business_name, status) VALUES
('10000000-0000-0000-0000-000000000001', 'TC01', 'Primary Village Cluster Hub 01', 'ACTIVE'),
('10000000-0000-0000-0000-000000000002', 'TC02', 'Secondary Regional Station 02', 'ACTIVE')
ON CONFLICT (trade_center_code) DO NOTHING;

INSERT INTO user_trade_center_mappings (id, user_id, trade_center_id, mapping_type, valid_until) VALUES
(gen_random_uuid(), 'b0000000-0000-0000-0000-000000000002', '10000000-0000-0000-0000-000000000001', 'PRIMARY', NULL),
(gen_random_uuid(), 'b0000000-0000-0000-0000-000000000002', '10000000-0000-0000-0000-000000000002', 'TEMPORARY', '2026-12-31 23:59:59+00'),
(gen_random_uuid(), 'c0000000-0000-0000-0000-000000000003', '10000000-0000-0000-0000-000000000002', 'PRIMARY', NULL),
(gen_random_uuid(), 'c0000000-0000-0000-0000-000000000003', '10000000-0000-0000-0000-000000000001', 'TEMPORARY', '2026-10-01 00:00:00+00')
ON CONFLICT ON CONSTRAINT uix_user_tc_mapping DO NOTHING;
