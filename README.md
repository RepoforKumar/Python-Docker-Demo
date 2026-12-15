# Python Docker Demo

A small Python HTTP service packaged as a Docker container. The project demonstrates the basics of building, running, testing, and health-checking a containerized Python application.

## What this project demonstrates

- A lightweight Python HTTP service with `/` and `/health` endpoints.
- A minimal Docker image based on the official Python slim image.
- Running the application as a non-root user.
- A container health check.
- Docker Compose configuration with read-only filesystem and reduced Linux capabilities.
- Unit tests using Python's standard library.
- GitHub Actions CI that runs tests, builds the image, starts a container, and checks its HTTP endpoints.

## Architecture

```mermaid
flowchart TD
    A[Client] -->|HTTP :8000| B[Docker Container]
    B --> C[Python HTTP Service]
    C --> D[Root endpoint /]
    C --> E[Health endpoint /health]
    F[GitHub Actions] --> G[Unit Tests]
    G --> H[Docker Image Build]
    H --> I[Container Smoke Test]
```

## Repository structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   └── test_app.py
├── .dockerignore
├── app.py
├── compose.yaml
├── Dockerfile
└── README.md
```

## Prerequisites

- Python 3.12 or newer for local execution and tests.
- Docker Engine with the Docker Compose plugin for container execution.

## Run locally with Python

No third-party Python packages are required.

```bash
python app.py
```

Open:

- http://localhost:8000/
- http://localhost:8000/health

Stop the service with `Ctrl+C`.

Run the unit tests in another terminal:

```bash
python -m unittest discover -s tests -v
```

## Build and run with Docker

Build the image:

```bash
docker build -t python-docker-demo:local .
```

Start the container:

```bash
docker run --detach --name python-docker-demo --publish 8000:8000 python-docker-demo:local
```

Check the endpoints:

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
docker ps
docker inspect --format='{{.State.Health.Status}}' python-docker-demo
```

View logs and stop/remove the container:

```bash
docker logs python-docker-demo
docker rm --force python-docker-demo
```

## Run with Docker Compose

Start the service:

```bash
docker compose up --build --detach
```

Check status and logs:

```bash
docker compose ps
docker compose logs --follow
```

Test the service:

```bash
curl http://localhost:8000/health
```

Stop and remove the container:

```bash
docker compose down
```

The Compose example applies basic container hardening: non-root execution is configured in the image, the root filesystem is read-only, Linux capabilities are dropped, and privilege escalation is disabled. These are useful baseline controls, not a complete production security configuration.

## Configuration

| Setting | Default | Purpose |
|---|---|---|
| `PORT` | `8000` | Port on which the Python service listens |
| Published port | `8000` | Host port mapped to the container port in the examples |

To change the application port, set `PORT` and update the container port mapping accordingly.

## GitHub Actions CI

The workflow in [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on pushes and pull requests targeting `main`, and can also be started manually.

It performs:

1. Python unit tests.
2. Docker image build.
3. Container startup on the GitHub-hosted runner.
4. HTTP smoke tests for the root and health endpoints.
5. Container cleanup.

The workflow validates the application and Docker build; it does not publish the image to a registry or deploy it to a server.

## Troubleshooting

| Problem | What to check |
|---|---|
| Port 8000 is already in use | Stop the process using the port or change the host-side port mapping. |
| Container exits immediately | Run `docker logs python-docker-demo` to inspect startup errors. |
| Health status is starting or unhealthy | Check container logs and verify the health endpoint responds inside the container. |
| Docker command is unavailable | Confirm Docker Engine is installed, running, and available in the terminal's PATH. |
| Compose reports a configuration error | Check that Docker Compose v2 is installed and run `docker compose config`. |

## Scope and limitations

This is a learning project for Python application containerization. It is intentionally small and does not include authentication, persistence, TLS termination, orchestration, or production deployment. A successful CI run demonstrates that the included tests, image build, and container smoke tests passed on the GitHub-hosted runner.
