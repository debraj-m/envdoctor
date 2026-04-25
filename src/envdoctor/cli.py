from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import sys
from pathlib import Path
from typing import Any


DEFAULT_COMMANDS = ["git", "python3"]


def port_open(port: int) -> bool:
    sock = socket.socket()
    try:
        sock.settimeout(0.2)
        return sock.connect_ex(("127.0.0.1", int(port))) == 0
    finally:
        sock.close()


def command_info(command: str) -> dict[str, Any]:
    path = shutil.which(command)
    return {"command": command, "found": bool(path), "path": path}


def check(
    require_env: list[str] | None = None,
    ports: list[int] | None = None,
    commands: list[str] | None = None,
    files: list[str] | None = None,
) -> dict[str, Any]:
    require_env = require_env or []
    ports = ports or []
    commands = commands or DEFAULT_COMMANDS
    files = files or []
    missing_env = [name for name in require_env if not os.getenv(name)]
    command_results = [command_info(command) for command in commands]
    missing_files = [file for file in files if not Path(file).exists()]
    busy_ports = [int(port) for port in ports if port_open(int(port))]
    issues = []
    if missing_env:
        issues.append("missing environment variables")
    if any(not item["found"] for item in command_results):
        issues.append("missing commands")
    if missing_files:
        issues.append("missing files")
    if busy_ports:
        issues.append("busy ports")
    return {
        "python": sys.version.split()[0],
        "commands": command_results,
        "missing_env": missing_env,
        "missing_files": missing_files,
        "busy_ports": busy_ports,
        "ok": not issues,
        "issues": issues,
    }


def print_report(report: dict[str, Any]) -> None:
    print(f"python: {report['python']}")
    print(f"ok: {report['ok']}")
    for command in report["commands"]:
        marker = "yes" if command["found"] else "no"
        print(f"command {command['command']}: {marker}")
    if report["missing_env"]:
        print("missing env:", ", ".join(report["missing_env"]))
    if report["missing_files"]:
        print("missing files:", ", ".join(report["missing_files"]))
    if report["busy_ports"]:
        print("busy ports:", ", ".join(map(str, report["busy_ports"])))
    if report["issues"]:
        print("issues:", ", ".join(report["issues"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Diagnose local dev environment issues.")
    parser.add_argument("--require-env", nargs="*", default=[])
    parser.add_argument("--port", action="append", type=int, default=[])
    parser.add_argument("--command", action="append", default=[])
    parser.add_argument("--file", action="append", default=[])
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on-issue", action="store_true")
    args = parser.parse_args()
    report = check(args.require_env, args.port, args.command or None, args.file)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)
    if args.fail_on_issue and not report["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
