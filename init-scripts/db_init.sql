CREATE user api_service createrole;
ALTER USER api_service WITH password 'dRx_lKF5Zp';
GRANT CREATE ON DATABASE dev TO api_service;
CREATE SCHEMA IF NOT EXISTS api_service;
GRANT ALL ON SCHEMA api_service TO api_service;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA api_service TO api_service;
ALTER ROLE api_service SET search_path to "api_service";
CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA pg_catalog;