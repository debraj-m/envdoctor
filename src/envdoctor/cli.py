import argparse, os, shutil, socket, sys

def port_open(port):
    sock = socket.socket()
    try:
        return sock.connect_ex(('127.0.0.1', int(port))) == 0
    finally:
        sock.close()

def check(require_env=None, ports=None):
    require_env = require_env or []
    ports = ports or []
    return {
        'python': sys.version.split()[0],
        'git': bool(shutil.which('git')),
        'node': bool(shutil.which('node')),
        'docker': bool(shutil.which('docker')),
        'missing_env': [name for name in require_env if not os.getenv(name)],
        'busy_ports': [int(p) for p in ports if port_open(p)],
    }

def main():
    parser = argparse.ArgumentParser(description='Diagnose local dev environment issues.')
    parser.add_argument('--require-env', nargs='*', default=[])
    parser.add_argument('--port', action='append', default=[])
    args = parser.parse_args()
    for key, value in check(args.require_env, args.port).items():
        print(f'{key}: {value}')

if __name__ == '__main__':
    main()
