import asyncio
import asyncssh
import os
import pathlib
import random
import sys

class SSHServer(asyncssh.SSHServer):
  connection_count = 0
  MAX_CONNECTIONS = 100

  def connection_made(self, conn):
    if self.connection_count >= SSHServer.MAX_CONNECTIONS:
      conn.abort()
      return
    self.connection_count += 1

  def connection_lost(self, exc):
    self.connection_count -= 1

  def begin_auth(self, username):
    return False

def load_trollface():
  trollface_path = pathlib.Path('trollface.txt')
  with open(trollface_path) as tfile:
    lines = tfile.read().splitlines()
  width = max(len(line) for line in lines)
  height = len(lines)
  return lines, width, height

colors = ['\x1b[31m', '\x1b[32m', '\x1b[33m', '\x1b[34m', '\x1b[35m', '\x1b[36m']
tf_lines, tf_width, tf_height = load_trollface()

async def handle_client(process: asyncssh.SSHServerProcess):
  width, height, _, _ = process.term_size
  if width < tf_width or height < tf_height:
    process.stderr.write('make your terminal a little bigger...')
    process.exit(420)

  color = random.choice(colors)

  x = random.randint(0, width - tf_width)
  y = random.randint(0, height - tf_height)
  direction_x = random.choice([-2, -1, 1, 2])
  direction_y = random.choice([-1, 1])

  async def animation_loop():
    nonlocal x, y, direction_x, direction_y, color

    try:
      while True:
        # Move cursor home and clear screen
        output = '\x1b[H\x1b[2J'
        for i, line in enumerate(tf_lines):
          output += f'\x1b[{y + i + 1};{x + 1}H{color}{line}\x1b[0m'

        process.stdout.write(output)

        x += direction_x
        y += direction_y

        if x + tf_width >= width:
          color = random.choice(colors)
          x = width - tf_width
          if direction_x > 0:
            direction_x *= -1
        elif x <= 0:
          color = random.choice(colors)
          x = 0
          if direction_x < 0:
            direction_x *= -1
        if y + tf_height >= height:
          color = random.choice(colors)
          y = height - tf_height
          if direction_y > 0:
            direction_y *= -1
        elif y <= 0:
          color = random.choice(colors)
          y = 0
          if direction_y < 0:
            direction_y *= -1

        await asyncio.sleep(0.1)
    except asyncio.CancelledError:
      pass

  animation_task = asyncio.create_task(animation_loop())

  async def listen_loop():
    while True:
      try:
        data = await process.stdin.read(1)
        if not data or data in ('\x03', '\x04'): # Ctrl+C or Ctrl+D
          animation_task.cancel()
          break
      except asyncssh.TerminalSizeChanged:
        nonlocal width, height
        width, height, _, _ = process.term_size

  await listen_loop()
  process.exit(0)

def ensure_server_key(filename):
  key_file_path = pathlib.Path(filename)
  if not key_file_path.is_file():
    with open(key_file_path, 'xb') as key_file:
      key = asyncssh.generate_private_key('ssh-ed25519')
      key_bytes = key.export_private_key()
      key_file.write(key_bytes)
    os.chmod(key_file_path, 0o600)
  return asyncssh.read_private_key(key_file_path)

async def start_server(host, port, key_filename):
  server_key = ensure_server_key(key_filename)

  await asyncssh.create_server(
    SSHServer,
    host=host,
    port=port,
    server_host_keys=[server_key],
    process_factory=handle_client
  )

async def main():
  host = os.environ.get('HOST', '0.0.0.0')
  port = os.environ.get('PORT', '22')
  key_filename = os.environ.get('SSH_KEY_PATH', '/data/private.key')

  try:
    await start_server(host, port, key_filename)
  except PermissionError:
    print('needs to be run with sudo', file=sys.stderr)
    exit(69)

  print(f'runnin ssh server on port {port}')

  await asyncio.Event().wait()

if __name__ == '__main__':
  asyncio.run(main())
