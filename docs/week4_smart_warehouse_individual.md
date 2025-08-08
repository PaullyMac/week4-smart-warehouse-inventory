# Week 4 - Smart Warehouse & Inventory Management with Barcode Scanning, Visualization via Metabase & Chart.js

**Names:** Paul Angelo O. Macaraeg  
**Date:** August 5, 2025  
**Internship Program:** 5-Week Data Science Internship  

---

## Project Overview
A containerized Smart Warehouse system demonstrating end-to-end inventory tracking using mock barcode scans. Data flows from a Flask microservice into PostgreSQL, is exposed via a Laravel API bridge, and visualized both with a custom Chart.js dashboard (Next.js) and an analytics dashboard in Metabase.

### Technology Stack
- Containerization: Docker & Docker Compose
- Database: PostgreSQL
- Backend (RFID/Barcode microservice): Python (Flask)
- API Bridge: Laravel (PHP)
- Frontend: Next.js (React/TypeScript), Chart.js
- Analytics: Metabase
- Data tooling: Python (pandas) for mock data generation

---

## Step 0: Prerequisites & Project Setup (Structure, Docker, Build)
Initial scaffolding, container definitions, and successful image builds.

- Project structure overview

![Project tree](./screenshots/01_project_tree.png)

- Docker Compose services (db, backend, frontend, metabase, etc.)

![docker-compose.yml](./screenshots/02_docker_compose_file.png)

- Backend and Frontend Dockerfiles

![Backend Dockerfile](./screenshots/05_backend_dockerfile.png)

![Frontend Dockerfile](./screenshots/06_frontend_dockerfile.png)

- Successful Docker build

![Build success](./screenshots/07_build_success.png)

---

## Step 1: Prepare Mock Inventory Dataset
Generate a realistic inventory dataset for scans and stock levels. The dataset is used to seed the database and drive dashboards.

- Mock data created (e.g., via `scripts/mockdata.py`) and unified CSV output

![Mock data created](./screenshots/04_mockdata_created.png)

---

## Step 2: Set Up PostgreSQL Database
Provision schema and seed data in PostgreSQL.

- Initialization SQL defining tables and indexes

![init.sql](./screenshots/03_init_sql.png)

- Verify row counts after reset/seed

![Rowcount after reset](./screenshots/08_rowcount_post_reset.png)

---

## Step 3: Build Flask Microservice for Barcode Scanning
Implement a lightweight Python service to process barcode/RFID scans and persist inventory movements in PostgreSQL.

- Python dependencies for the microservice

![Backend requirements](./screenshots/09_backend_requirements.png)

- Database helper for connecting and querying PostgreSQL

![DB helper](./screenshots/10_db_helper.png)

- Flask routes for scan ingestion and query endpoints

![Main.py routes](./screenshots/11_main_py_routes.png)

- Rebuild/restart backend after changes

![Backend rebuild](./screenshots/12_backend_rebuild.png)

- Sample inventory count/readiness check

![Inventory count](./screenshots/13_inventory_count.png)

---

## Step 4: Integrate Laravel API with Flask
Use Laravel as an API layer to interact with the Flask microservice and expose endpoints to the frontend or external clients.

- Environment configuration for Laravel (service URLs, DB, keys)

![.env.local / environment](./screenshots/22_env_local_file.png)

- Serve the Laravel app

![Laravel serve](./screenshots/21_laravel_serve.png)

- Route listing confirming endpoints

![Route list](./screenshots/22_route_list.png)

- Successful end-to-end API call (PowerShell test invoking the Laravel endpoint which bridges to Flask)

![Successful call](./screenshots/23-success-call.png)

---

## Step 5: Visualize with Chart.js (Frontend)
Render a lightweight operational dashboard in the Next.js frontend using Chart.js.

- Frontend dashboard code

![Dashboard code (Chart.js)](./screenshots/14_dashboard_code.png)

- Rendered Chart.js dashboard

![Dashboard render (Chart.js)](./screenshots/15_dashboard_render.png)

---

## Step 6: Set Up Metabase Dashboard
Create self-serve analytics with Metabase, connect to the same PostgreSQL, design questions, build a dashboard, and embed it.

- Connect Metabase to PostgreSQL

![Metabase DB connection](./screenshots/16_metabase_connect.png)

- Example questions/visualizations

![Daily scans](./screenshots/17_daily_scans.png)

![IN vs OUT pie](./screenshots/18_in_out_pie.png)

![Top SKU bar](./screenshots/19_top_sku_bar.png)

- Final Metabase dashboard

![Metabase dashboard](./screenshots/20_metabase_dashboard.png)

- Generate public link for embedding

![Metabase public link](./screenshots/24_metabase_embed_public.png)

- Embedded Metabase dashboard in the app (iframe)

![Embedded dashboard iframe](./screenshots/25_dashboard_iframe.png)

---

## Notes & Key Paths
- Mock data script: `scripts/mockdata.py`
- Database seed and schema: `db/init.sql`, CSV: `db/data/inventory_unified.csv`
- Flask microservice: `backend/app/main.py`, `backend/app/db.py`, `backend/requirements.txt`
- API bridge (Laravel): `rfid-bridge/` (routes, controllers, .env)
- Frontend (Next.js): `frontend/nextjs-app/` (Chart.js page/components)
- Analytics (Metabase): `metabase/` service via Docker Compose
- Orchestration: `docker-compose.yml`

This completes the Week 4 Smart Warehouse implementation from data generation to analytics and embedded dashboards.
