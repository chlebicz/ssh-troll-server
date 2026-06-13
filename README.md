# SSH Troll Server

![Demonstration screenshot](screenshot.png)

An SSH server that displays a bouncing trollface in the terminal. For a demo check out:
```bash
ssh chlebi.cz
```

## Recommended Setup (Docker)

The easiest way to run this server is by using **Docker Compose**. This handles dependencies, permissions (for port 22), and persistent SSH keys automatically.

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

### Quick Start
1. Clone the repository:
   ```bash
   git clone https://github.com/chlebicz/ssh-troll-server
   cd ssh-troll-server
   ```
2. Start the server:
   ```bash
   docker compose up -d
   ```
3. Connect using ssh:
   ```bash
   ssh localhost
   ```

## Configuration

You can customize the listen host and port by passing environment variables:
```bash
HOST=127.0.0.1 PORT=2222 docker compose up -d
```

## Manual setup

This app requires at least Python 3.10. If you wish to run the script manually:
1. Set up virtual environment: `python -m venv .venv`
2. Install dependencies: `.venv/bin/pip install -r requirements.txt`
3. Run as root (required for port 22): `sudo SSH_KEY_PATH=private.key .venv/bin/python main.py`

You can customise the listen host and port using `HOST` and `PORT` environment variables.
