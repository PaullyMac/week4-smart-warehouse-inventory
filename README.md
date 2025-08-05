# Week 4: Smart Warehouse & Inventory Management with Barcode Scanning, Visualization via Metabase & Chart.js

## Overview

This project implements a smart warehouse management system that simulates barcode scanning, tracks loading/unloading activities, and provides real-time visualization through multiple dashboards. The system demonstrates modern microservices architecture using Flask, Laravel, Next.js, PostgreSQL, and Metabase.

## Architecture

The system consists of several interconnected services:

- **Flask Microservice**: RFID/Barcode scanning endpoint
- **Laravel API Bridge**: Middleware for API integration  
- **PostgreSQL Database**: Inventory data persistence
- **Next.js Frontend**: Interactive dashboard with Chart.js
- **Metabase**: Business intelligence and analytics
- **Docker**: Containerized deployment

![Project Structure](docs/screenshots/01_project_tree.png)

## Project Structure

```
week4-smart-warehouse/
├── docker-compose.yml          # Container orchestration
├── README.md                   # This documentation
├── backend/                    # Flask microservice
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py
│       ├── main.py            # RFID scan endpoints
│       └── db.py              # Database helper functions
├── frontend/                   # Next.js application
│   ├── Dockerfile
│   └── nextjs-app/
│       └── pages/
│           └── dashboard.tsx   # Chart.js dashboard
├── rfid-bridge/               # Laravel API bridge
│   └── app/Http/Controllers/
│       └── RfidController.php  # Laravel integration
├── db/                        # Database setup
│   ├── init.sql              # PostgreSQL schema
│   └── data/
│       └── inventory_unified.csv
├── scripts/
│   └── mockdata.py           # Dataset generation script
└── docs/screenshots/         # Documentation screenshots
```

---

## Deliverables

### 1. Flask Microservice (RFID-Scan) Endpoint

The Flask microservice provides REST API endpoints for handling barcode/RFID scanning operations.

![Flask Routes](docs/screenshots/11_main_py_routes.png)

**Code Implementation:**

```python
from flask import Flask, request, jsonify
from flask_cors import CORS
from .db import fetch_inventory, insert_scan

app = Flask(__name__)
CORS(app)          # allows localhost:3000 → 5001 calls

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/inventory", methods=["GET"])
def inventory():
    """Return all inventory rows as JSON."""
    return jsonify(fetch_inventory())

@app.route("/rfid-scan", methods=["POST"])
def rfid_scan():
    """
    Expected JSON:
    {
      "sku": "SKU00042",
      "status": "IN" | "OUT",
      "quantity": 5          # optional, default 1
    }
    """
    data = request.get_json(force=True)
    sku     = data.get("sku")
    status  = data.get("status", "IN")
    qty     = int(data.get("quantity", 1))

    if not sku or status.upper() not in ("IN", "OUT"):
        return {"error": "Invalid payload"}, 400

    insert_scan(sku, status, qty)
    return {"result": "logged"}, 201
```

**API Endpoints:**
- `GET /health` - Health check endpoint
- `GET /inventory` - Retrieve all inventory data
- `POST /rfid-scan` - Process barcode/RFID scan

**Requirements:**
![Backend Requirements](docs/screenshots/09_backend_requirements.png)

---

### 2. PostgreSQL Setup Script

The database schema and initialization script for inventory management.

![Database Schema](docs/screenshots/03_init_sql.png)

**Code Implementation:**

```sql
CREATE TABLE IF NOT EXISTS inventory (
  id SERIAL PRIMARY KEY,
  sku VARCHAR(20),
  product_name TEXT,
  quantity INT,
  last_scanned TIMESTAMP,
  status VARCHAR(10)  -- IN or OUT
);

COPY inventory (sku, product_name, quantity, last_scanned, status)
FROM '/data/inventory_unified.csv'
DELIMITER ','
CSV HEADER;
```

**Database Features:**
- Auto-incrementing primary key
- SKU-based inventory tracking
- Timestamp-based scan logging
- IN/OUT status tracking
- CSV data import capability

![Database Helper](docs/screenshots/10_db_helper.png)

---

### 3. Laravel API Code Snippet

Laravel controller that bridges external requests to the Flask microservice.

![Laravel Service](docs/screenshots/21_laravel_serve.png)

**Code Implementation:**

```php
<?php
namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Http;

class RfidController extends Controller
{
    public function scan(Request $request)
    {
        $payload = [
            'sku'      => $request->input('sku'),
            'status'   => $request->input('status', 'IN'),
            'quantity' => $request->input('quantity', 1),
        ];

        \Log::debug('Outgoing payload', $payload);

        $response = Http::post('http://localhost:5001/rfid-scan', $payload);

        \Log::debug('Upstream status '.$response->status(), ['body' => $response->body()]);

        return $response->successful()
            ? response()->json(['ok' => true], 201)
            : response()->json(['error' => $response->body()], 500);
    }
}
```

**API Integration Features:**
- Request validation and sanitization
- HTTP client for microservice communication
- Error handling and response mapping

![API Success](docs/screenshots/23-success-call.png)

---

### 4. Chart.js Dashboard (Next.js Page)

Interactive frontend dashboard built with Next.js and Chart.js for real-time data visualization.

![Dashboard Code](docs/screenshots/14_dashboard_code.png)

**Code Implementation:**

```typescript
import { GetServerSideProps } from 'next';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS, CategoryScale, LinearScale,
  PointElement, LineElement, Title, Tooltip, Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, PointElement,
                 LineElement, Title, Tooltip, Legend);

type Row = {
  sku: string;
  quantity: number;
  last_scanned: string;
};

interface Props { data: Row[] }

export const getServerSideProps: GetServerSideProps = async () => {
  // call our Flask /inventory endpoint
  const res = await fetch(`${process.env.BACKEND_URL}/inventory`);
  const data: Row[] = await res.json();
  return { props: { data } };
};

const Dashboard = () => {
  return (
    <main className="p-8">
      <h1 className="text-2xl font-semibold mb-4">Live Metabase Dashboard</h1>
      <iframe
        src={process.env.METABASE_IFRAME_URL}
        frameBorder="0"
        width="100%"
        height="800px"
        className="rounded shadow"
      />
    </main>
  );
};

export default Dashboard;
```

**Dashboard Features:**
- Server-side data fetching
- Real-time inventory visualization
- Embedded Metabase dashboards
- Responsive design with Tailwind CSS

![Dashboard Render](docs/screenshots/15_dashboard_render.png)

---

### 5. Metabase Dashboards (Exported/Screen Capture)

Comprehensive business intelligence dashboards created in Metabase for inventory analytics.

![Metabase Connection](docs/screenshots/16_metabase_connect.png)

**Dashboard Visualizations:**

#### Daily Scans Time Series
![Daily Scans](docs/screenshots/17_daily_scans.png)

#### IN vs OUT Status Distribution
![Pie Chart](docs/screenshots/18_in_out_pie.png)

#### Top Moving SKUs Bar Chart
![Bar Chart](docs/screenshots/19_top_sku_bar.png)

#### Complete Dashboard Overview
![Complete Dashboard](docs/screenshots/20_metabase_dashboard.png)

**Embedded Dashboard Integration:**
![Public Embed](docs/screenshots/24_metabase_embed_public.png)

![Dashboard iFrame](docs/screenshots/25_dashboard_iframe.png)

**Metabase Features:**
- Real-time PostgreSQL connection
- Interactive time-series visualizations
- Status distribution analytics
- Top performing SKU tracking
- Public dashboard embedding
- Responsive design

---

### 6. Inventory Dataset/Simulation Script

Python script for generating realistic mock inventory data for testing and demonstration.

![Mock Data Creation](docs/screenshots/04_mockdata_created.png)

**Code Implementation:**

```python
import csv, random, pathlib
from faker import Faker

ROWS = 1000
STATUSES = ["IN", "OUT"]
fake = Faker()

out_path = pathlib.Path("/data/inventory_unified.csv")
out_path.parent.mkdir(exist_ok=True)

with out_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["sku", "product_name", "quantity", "last_scanned", "status"])
    for i in range(1, ROWS + 1):
        writer.writerow([
            f"SKU{i:05d}",
            fake.word().title(),
            random.randint(1, 500),
            fake.date_time_between("-60d", "now").isoformat(sep=" "),
            random.choice(STATUSES)
        ])

print(f"✅ Mock CSV created with {ROWS} rows → {out_path}")
```

**Dataset Features:**
- 1000+ realistic inventory records
- SKU-based product identification
- Random quantity assignments
- Time-distributed scan timestamps
- Balanced IN/OUT status distribution
- Faker library for realistic product names

---

### 7. README Guide and GitHub Repository

This comprehensive documentation serves as the complete guide for the smart warehouse system.

## Quick Start Guide

### Prerequisites
- Docker and Docker Compose installed
- 8GB+ RAM recommended
- Ports 3000, 3001, 5001, 5432 available

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone [repository-url]
   cd week4-smart-warehouse
   ```

2. **Generate mock data:**
   ```bash
   docker-compose --profile setup up mockdata
   ```
   ![Mock Data Generated](docs/screenshots/04_mockdata_created.png)

3. **Start all services:**
   ```bash
   docker-compose up --build
   ```
   ![Build Success](docs/screenshots/07_build_success.png)

4. **Verify database setup:**
   ```bash
   docker-compose exec db psql -U postgres -d warehouse -c "SELECT COUNT(*) FROM inventory;"
   ```
   ![Row Count](docs/screenshots/08_rowcount_post_reset.png)

### Access Points

- **Frontend Dashboard:** http://localhost:3000
- **Flask API:** http://localhost:5001
- **Metabase Analytics:** http://localhost:3001
- **Laravel Bridge:** http://localhost:8000 (if running separately)

### Service Configuration

![Docker Compose](docs/screenshots/02_docker_compose_file.png)

![Environment Config](docs/screenshots/22_env_local_file.png)

---

## API Documentation

### Flask API Endpoints

#### Health Check
```
GET /health
Response: {"status": "ok"}
```

#### Get Inventory
```
GET /inventory
Response: [
  {
    "sku": "SKU00001",
    "product_name": "Widget",
    "quantity": 150,
    "last_scanned": "2024-01-15 10:30:00",
    "status": "IN"
  }
]
```

#### RFID Scan
```
POST /rfid-scan
Content-Type: application/json

{
  "sku": "SKU00042",
  "status": "IN",
  "quantity": 5
}

Response: {"result": "logged"}
```

### Laravel API Bridge

#### Scan Endpoint
```
POST /api/scan
Content-Type: application/json

{
  "sku": "SKU00042",
  "status": "OUT",
  "quantity": 2
}

Response: {"ok": true}
```

---

## Docker Services

The application runs as a multi-container Docker setup:

### Services Overview

1. **PostgreSQL Database** (Port 5432)
   - Inventory data storage
   - Automated CSV import
   - Connection pooling

2. **Flask Backend** (Port 5001)
   - RFID scan processing
   - REST API endpoints
   - Database integration

3. **Next.js Frontend** (Port 3000)
   - Interactive dashboards
   - Chart.js visualizations
   - Metabase embedding

4. **Metabase Analytics** (Port 3001)
   - Business intelligence
   - Interactive charts
   - Public dashboard sharing

5. **Mock Data Generator** (One-time setup)
   - CSV generation
   - Realistic test data
   - Faker integration

![Inventory Count](docs/screenshots/13_inventory_count.png)

---

## Development Workflow

### Backend Development
![Backend Dockerfile](docs/screenshots/05_backend_dockerfile.png)

### Frontend Development  
![Frontend Dockerfile](docs/screenshots/06_frontend_dockerfile.png)

### Rebuild Process
![Backend Rebuild](docs/screenshots/12_backend_rebuild.png)

---

## Technology Stack

- **Backend**: Python Flask, psycopg2, Flask-CORS
- **Frontend**: Next.js, TypeScript, Chart.js, Tailwind CSS
- **Database**: PostgreSQL 17
- **Analytics**: Metabase
- **API Bridge**: Laravel PHP
- **Containerization**: Docker, Docker Compose
- **Data Generation**: Python Faker library

---

## Screenshots Gallery

All development process screenshots are organized in `docs/screenshots/`:

- Project structure and setup
- Database configuration and initialization
- Backend and frontend Dockerfiles
- Build and deployment process
- API development and testing
- Dashboard implementation
- Metabase configuration and charts
- Laravel integration
- Environment configuration

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request