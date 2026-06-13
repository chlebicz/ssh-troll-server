# SSH Troll Server

![Demonstration screenshot](screenshot.png)

An SSH server that displays a bouncing trollface in the terminal. For a demo check out:
```bash
ssh chlebi.cz
```

## Setup

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Running

By default the server uses port 22. You need to use sudo to listen on that port:

```bash
sudo .venv/bin/python main.py
```

You can change the host and port using environment variables:

```bash
HOST=127.0.0.1 PORT=6969 .venv/bin/python main.py
```

## License

This project is licensed under the Beerware License. See the [LICENSE](LICENSE) file for details.
