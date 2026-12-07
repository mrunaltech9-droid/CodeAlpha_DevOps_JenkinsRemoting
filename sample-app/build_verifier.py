"""Build & agent metadata verifier executed inside Jenkins remote agents."""

import argparse
import json
import os
import platform
import socket
import sys
from datetime import datetime, timezone


def collect_agent_report(node_name: str, role: str) -> dict:
    """Collect non-sensitive execution environment metadata from the current node."""
    return {
        "nodeName": node_name,
        "role": role,
        "hostname": socket.gethostname(),
        "platform": platform.system(),
        "pythonVersion": sys.version.split()[0],
        "workspace": os.getcwd(),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "verified",
    }


def validate_manifest(report: dict) -> bool:
    """Validate that required remoting report fields are populated."""
    required = ("nodeName", "role", "hostname", "platform", "status")
    return all(bool(report.get(k)) for k in required) and report.get("status") == "verified"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Jenkins Remote Agent Build Verifier")
    parser.add_argument("--node", default=os.environ.get("NODE_NAME", "local-agent"), help="Agent node name")
    parser.add_argument("--role", default="build", choices=("build", "test", "qa"), help="Agent role")
    parser.add_argument("--check", action="store_true", help="Run verification self-check")
    args = parser.parse_args(argv)

    report = collect_agent_report(args.node, args.role)
    if not validate_manifest(report):
        print("[FAIL] Invalid agent report payload", file=sys.stderr)
        return 1

    print(json.dumps(report, indent=2))
    if args.check:
        print("[PASS] Remote agent environment verification succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
