# NetConfig API

A Python backend for managing a network lab. An operator can group devices into projects, store device credentials, send configuration over SSH, and inspect the resulting deployment history. You can try the inventory and authentication endpoints without connecting a network device.

## Architecture

```mermaid
flowchart LR
    Client -->|HTTP| Router[FastAPI routers]
    Router --- Schema[Pydantic request and response schemas]
    Router --> Service[Service functions]
    Service --> Models[SQLAlchemy models]
    Models --> DB[(MariaDB)]
    Service -->|Deploy only| Netmiko
    Netmiko -->|SSH| Device[Lab device]
    Alembic --> DB
```

For example, `POST /credentials/` validates the request in FastAPI, calls the credential service to encrypt the secret fields with Fernet, and stores the record in MariaDB. The response exposes only the ID, name and username. Common configuration, sessions, error mapping and security helpers live in `backend/app/core/`.

## Run with Docker

1. Copy `.env.example` to `.env` in the project root.
2. Set distinct `DB_PASSWORD` and `DB_ROOT_PASSWORD` values. Set `ADMIN_USERNAME`, `ADMIN_PASSWORD` and optionally `ADMIN_EMAIL` for your first administrator.
3. Generate two independent values. These commands use only the Python standard library. If Python is not installed locally, replace `python` with `docker run --rm python:3.13-slim python`.

   ```sh
   python -c "import secrets
   print(secrets.token_urlsafe(48))"
   python -c "import base64, secrets
   print(base64.urlsafe_b64encode(secrets.token_bytes(32)).decode())"
   ```

   Put the first value in `JWT_SECRET` and the second in `FERNET_KEY`. To call the API from a browser app, set `CORS_ORIGINS` to a comma-separated list of origins, such as `http://localhost:3000`. Keep the Fernet key when restarting with existing data. Replacing it makes existing device credentials unreadable.

4. From the project root, run:

   ```sh
   docker compose up --build -d
   docker compose logs backend
   ```

Open [the interactive API docs](http://127.0.0.1:8000/docs). Compose waits for MariaDB, applies all Alembic migrations, seeds the admin, then starts Uvicorn. The seed leaves an existing username untouched. Changing `ADMIN_PASSWORD` does not reset an existing password. `docker compose down` stops the services and leaves the database in `db/data/`.

## Run the API locally

Use Python 3.13 and the same configured `.env`. Leave `DB_HOST=127.0.0.1`. Start only MariaDB with Compose, then run the API from a virtual environment:

```sh
docker compose up -d --wait db
cd backend
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
alembic upgrade head
python -m app.seed
uvicorn app.main:app --reload
```

On Windows PowerShell, use `py -3.13 -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the environment steps.

## Try the API

In a shell with `curl`, set `ADMIN_USERNAME` and `ADMIN_PASSWORD` to the values you chose. Login accepts form data:

```sh
curl -sS http://127.0.0.1:8000/auth/login \
  --data-urlencode "username=$ADMIN_USERNAME" \
  --data-urlencode "password=$ADMIN_PASSWORD"
```

Set `TOKEN` to the returned `access_token`. Create a project and read the inventory:

```sh
curl -sS http://127.0.0.1:8000/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Branch lab","description":"Office test devices"}'

curl -sS http://127.0.0.1:8000/projects/ -H "Authorization: Bearer $TOKEN"
```

User management requires the admin role, and the last admin cannot be deleted or demoted. Other authenticated users share the inventory. List endpoints accept `limit` (1-500, default 100) and `offset`. Creating returns `201` and deleting returns `204`. In `PATCH` bodies an omitted field stays unchanged and `null` clears an optional field.

Errors return a `detail` field: `404` for a missing resource or reference, `409` for a duplicate or for deleting a credential or proxy that a device still uses, and `422` for invalid input. Deleting a project, template or user keeps the related devices and history and clears the reference.

`POST /deploy/` streams newline-delimited JSON (`application/x-ndjson`), one event object per line. It enters configuration mode and sends each line of `config`, so send configuration commands without `configure terminal` or `end`. A line the device rejects with an IOS-style `%` error stops the deployment. Problems found before connecting, such as a device without a credential, return a normal HTTP error; failures after streaming starts arrive as an `error` event.

## Tests and checks

Use a disposable MariaDB instance. The tests migrate `netconfig_test` and clear its application tables between cases. Run this from a shell with Docker:

```sh
docker run -d --rm --name netconfig-test \
  -p 127.0.0.1:43306:3306 \
  -e MARIADB_DATABASE=netconfig_test -e MARIADB_USER=test \
  -e MARIADB_PASSWORD=test -e MARIADB_RANDOM_ROOT_PASSWORD=yes mariadb:11
```

Once `docker exec netconfig-test healthcheck.sh --connect --innodb_initialized` succeeds, run these from `backend/` with the virtual environment active:

```sh
ruff check .
ruff format --check .
python -m pytest -q
docker stop netconfig-test
```

GitHub Actions runs the same checks. Tests exercise password login, access control, encryption at rest, project and device operations, admin seeding and deployment history. The deployment tests replace Netmiko with a mock and check both the streamed events and the saved result.

## Known limitations and next steps

- Deployment connects directly to the device. Assigning a proxy does not route SSH through it. Proxy passwords are stored in plaintext. Leave them empty in demo data.
- Device private keys can be stored encrypted, but the deploy service currently uses only password and enable-password authentication.
- Deployment was tested against a MikroTik CHR 7.24 lab router (`mikrotik_routeros`). Other platforms are covered only by the mocked tests.
- Rejected configuration lines are detected only for IOS-style `%` error messages. Other platforms report a rejected line differently, such as `bad command name` or `failure:` on RouterOS, so the line counts as sent and the deployment can end as `success`.
- A line that changes the device prompt, such as a hostname or `/system identity` change, is applied but the deployment ends as `fail`. Netmiko keeps waiting for the old prompt until it times out, and the history log shows only that timeout.
- A deployment that stops part way leaves the lines sent before it applied. Nothing is rolled back, so check the device after a failure.
- History stores the submitted configuration and command output without redaction. Use synthetic data for demonstrations.
- Next steps: detect rejected lines per platform, handle prompt changes during a deployment, encrypt proxy credentials before implementing proxy routing, redact sensitive history fields, and test key-based authentication against a dedicated lab device.
