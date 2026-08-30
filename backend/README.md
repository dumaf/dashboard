# Purple Dashboard — Flask Backend

A secure, stateless Flask REST API backend for the Purple Dashboard. It provides **Authentication (JWT)**, **Role-Based Access Control (RBAC)**, direct proxy integration with **Malcolm Network Traffic Analysis Platform**, and **User Activity Monitoring**.

---

## Key Features

1. **Authentication (JWT & bcrypt)**
   - Secure registration, login, token refresh, and logout.
   - Passwords hashed using `bcrypt`.
   - Token revocation via in-memory JWT blocklist.

2. **Role-Based Access Control (RBAC)**
   - Numeric role hierarchy:
     - `superadmin` (Level 100) — Full system configuration & management.
     - `admin` (Level 50) — User management & activity monitoring.
     - `analyst` (Level 25) — Advanced network traffic analysis & Malcolm querying.
     - `user` (Level 10) — Dashboard view access.
   - Enforced cleanly via `@role_required(minimum_level)` decorators.

3. **Malcolm Proxy Querying**
   - Directly proxies network security & traffic analysis requests to Malcolm (never querying OpenSearch or Arkime directly).
   - **Malcolm Proxy (`/mapi/*`)**: Health (`/ping`, `/ready`, `/version`), index stats, document searches (`/document`), and field aggregations (`/agg/<fields>`).
   - **Arkime Viewer Proxy (`/arkime/api/*`)**: Session analysis (`/sessions`), connection graphs (`/connections`), SPI view (`/spiview`, `/spigraph`), unique field values (`/unique`), cluster health (`/eshealth`), and stats.

4. **User Activity & Audit Monitoring**
   - Automatically records user actions (register, login, failed attempts, logout, and API queries) with timestamp, IP address, and User-Agent.
   - Stored safely in SQLite using pre-compiled parameterized queries (`?`) to prevent SQL injection.
   - Admin-only endpoints for viewing paginated audit logs and system statistics.

5. **Zero Fallback Configuration**
   - All settings loaded from `.env`. Missing variables trigger an immediate crash on startup to prevent silent fallback misconfigurations.

---

## Project Structure

```
purple-dashboard/
├── requirements.txt            # Python dependencies
├── venv/                       # Python virtual environment
└── backend/
    ├── .env                    # Runtime environment variables (gitignored)
    ├── .env.example            # Environment template
    ├── purple.db               # SQLite database (gitignored, created at runtime)
    ├── run.py                  # Server entry point
    └── app/
        ├── factory.py          # Flask app factory, blueprints, CORS, rate limiting
        ├── config.py           # Strict environment variable parser
        ├── database.py         # SQLite connection manager & table initialization
        ├── extensions.py       # JWT instance & blocklist manager
        ├── models/
        │   └── user.py         # User CRUD & SQL queries
        ├── auth/
        │   └── routes.py       # Authentication endpoints (/api/auth/*)
        ├── rbac/
        │   └── decorators.py   # Role level enforcement decorators
        ├── malcolm/
        │   ├── service.py      # HTTP client for Malcolm /mapi/* and /arkime/api/*
        │   └── routes.py       # Malcolm proxy endpoints (/api/malcolm/*)
        ├── monitoring/
        │   └── routes.py       # User activity & audit log endpoints (/api/monitoring/*)
        └── utils/
            └── activity_logger.py # Audit logger helper
```

---

## API Request Flows

### 1. Authentication Flow
```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant AuthAPI as /api/auth
    participant UserDB as SQLite (users)
    participant LogDB as SQLite (activity_logs)

    Client->>AuthAPI: POST /api/auth/register (name, email, password, role)
    AuthAPI->>UserDB: Parameterized INSERT into users table
    AuthAPI->>LogDB: Log REGISTER action
    AuthAPI-->>Client: 201 Created

    Client->>AuthAPI: POST /api/auth/login (email, password)
    AuthAPI->>UserDB: SELECT * FROM users WHERE email = ?
    AuthAPI->>AuthAPI: Verify bcrypt password hash
    AuthAPI->>LogDB: Log LOGIN action
    AuthAPI-->>Client: 200 OK (access_token, refresh_token, user profile)

    Client->>AuthAPI: GET /api/auth/me (Header: Authorization Bearer <JWT>)
    AuthAPI-->>Client: 200 OK (user profile)
```

---

### 2. Malcolm Query Flow
```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant MalcolmAPI as /api/malcolm
    participant RBAC as @role_required(level)
    participant MalcolmProxy as Malcolm Engine Proxy
    participant LogDB as SQLite (activity_logs)

    Client->>MalcolmAPI: GET /api/malcolm/sessions?date=-1 (Header: Bearer <JWT>)
    MalcolmAPI->>RBAC: Validate JWT & check user role_level >= 25
    RBAC-->>MalcolmAPI: Authorized
    MalcolmAPI->>LogDB: Log API_ACCESS action (IP, User-Agent, Endpoint)
    MalcolmAPI->>MalcolmProxy: HTTP Digest/Basic Auth GET /arkime/api/sessions
    MalcolmProxy-->>MalcolmAPI: JSON Session Data
    MalcolmAPI-->>Client: 200 OK (Proxied Session Data)
```

---

### 3. Monitoring & Audit Log Flow
```mermaid
sequenceDiagram
    autonumber
    actor Admin
    participant MonAPI as /api/monitoring
    participant RBAC as @role_required(50)
    participant LogDB as SQLite (activity_logs)

    Admin->>MonAPI: GET /api/monitoring/logs?page=1&action=LOGIN
    MonAPI->>RBAC: Validate JWT & check user role_level >= 50
    RBAC-->>MonAPI: Authorized
    MonAPI->>LogDB: Parameterized SELECT from activity_logs WHERE action = ?
    LogDB-->>MonAPI: Result rows
    MonAPI-->>Client: 200 OK (Paginated audit logs)
```

---

## API Endpoints Summary

### Authentication (`/api/auth`)
| Method | Endpoint | Access Level | Description |
|---|---|---|---|
| `POST` | `/api/auth/register` | Public | Register a new user |
| `POST` | `/api/auth/login` | Public | Authenticate user & get JWTs |
| `POST` | `/api/auth/refresh` | Refresh Token | Issue new access token |
| `POST` | `/api/auth/logout` | User (10+) | Revoke active access token |
| `GET` | `/api/auth/me` | User (10+) | Get current user details |

### Malcolm Querying (`/api/malcolm`)
| Method | Endpoint | Access Level | Description | Proxies To |
|---|---|---|---|---|
| `GET` | `/api/malcolm/ping` | User (10+) | Malcolm health check | `/mapi/ping` |
| `GET` | `/api/malcolm/ready` | User (10+) | Malcolm readiness status | `/mapi/ready` |
| `GET` | `/api/malcolm/version` | User (10+) | Malcolm & OpenSearch version | `/mapi/version` |
| `GET` | `/api/malcolm/indices` | Analyst (25+) | List OpenSearch indices | `/mapi/indices` |
| `GET` | `/api/malcolm/ingest-stats` | Analyst (25+) | Ingest timestamps per sensor | `/mapi/ingest-stats` |
| `GET` | `/api/malcolm/fields` | User (10+) | Known field names & types | `/mapi/fields` |
| `POST` | `/api/malcolm/document` | Analyst (25+) | Document search query | `/mapi/document` |
| `GET/POST` | `/api/malcolm/agg/<fields>` | Analyst (25+) | Bucket aggregation on fields | `/mapi/agg/<fields>` |
| `GET/POST` | `/api/malcolm/sessions` | Analyst (25+) | Query network traffic sessions | `/arkime/api/sessions` |
| `GET/POST` | `/api/malcolm/connections` | Analyst (25+) | Network connection graph | `/arkime/api/connections` |
| `GET/POST` | `/api/malcolm/spiview` | Analyst (25+) | SPI field counts | `/arkime/api/spiview` |
| `GET/POST` | `/api/malcolm/spigraph` | Analyst (25+) | SPI field graph data | `/arkime/api/spigraph` |
| `GET/POST` | `/api/malcolm/unique` | Analyst (25+) | Unique field values | `/arkime/api/unique` |
| `GET` | `/api/malcolm/session/<id>` | Analyst (25+) | Session details by ID | `/arkime/api/session/<id>` |
| `GET` | `/api/malcolm/eshealth` | User (10+) | OpenSearch cluster health | `/arkime/api/eshealth` |
| `GET` | `/api/malcolm/stats` | Analyst (25+) | Node capture statistics | `/arkime/api/stats` |

### User Monitoring (`/api/monitoring`)
| Method | Endpoint | Access Level | Description |
|---|---|---|---|
| `GET` | `/api/monitoring/logs` | Admin (50+) | Paginated audit logs with filters |
| `GET` | `/api/monitoring/logs/user/<id>` | Admin (50+) | Logs for specific user |
| `GET` | `/api/monitoring/login-history` | Admin (50+) | Timeline of login/logout events |
| `GET` | `/api/monitoring/stats` | Admin (50+) | System user & activity summary |

---

## How to Run

1. **Activate Virtual Environment**:
   ```bash
   source venv/bin/activate
   ```

2. **Configure Environment Variables**:
   Copy `.env.example` to `backend/.env` and update credentials:
   ```bash
   cp backend/.env.example backend/.env
   ```

3. **Start the Flask Backend Server**:
   ```bash
   python backend/run.py
   ```
   The backend will start at `http://0.0.0.0:5000`.
