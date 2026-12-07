"""Validates Jenkins Remoting Docker Compose, JCasC config, and Jenkinsfiles."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "docker-compose.yml",
    "Jenkinsfile",
    ".env.example",
    "controller/Dockerfile",
    "controller/plugins.txt",
    "agents/Dockerfile.agent",
    "casc/jenkins.yaml",
    "jobs/01-agent-label-routing.Jenkinsfile",
    "jobs/02-distributed-parallel-pipeline.Jenkinsfile",
    "jobs/03-sample-app-ci.Jenkinsfile",
    "sample-app/build_verifier.py",
    "sample-app/test_build_verifier.py",
]

errors = []

for rel in REQUIRED_FILES:
    path = ROOT / rel
    if not path.is_file():
        errors.append(f"Missing required file: {rel}")
    else:
        print(f"[OK]   Found {rel}")

compose_text = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
for expected in ("jenkins-controller", "agent-build", "agent-test", "JENKINS_WEB_SOCKET", "jenkins-remoting-net"):
    if expected not in compose_text:
        errors.append(f"docker-compose.yml missing '{expected}'")
    else:
        print(f"[OK]   docker-compose.yml contains '{expected}'")

casc_text = (ROOT / "casc/jenkins.yaml").read_text(encoding="utf-8")
for expected in ("numExecutors: 0", "remotingSecurity:", "agent-linux-build", "agent-linux-test", "webSocket: true"):
    if expected not in casc_text:
        errors.append(f"casc/jenkins.yaml missing '{expected}'")
    else:
        print(f"[OK]   casc/jenkins.yaml enforces '{expected}'")

jenkinsfile_text = (ROOT / "Jenkinsfile").read_text(encoding="utf-8")
for expected in ("agent none", "linux && build", "linux && test"):
    if expected not in jenkinsfile_text:
        errors.append(f"Jenkinsfile missing '{expected}'")
    else:
        print(f"[OK]   Jenkinsfile contains '{expected}'")

if errors:
    for err in errors:
        print(f"[FAIL] {err}", file=sys.stderr)
    raise SystemExit(1)

print("[PASS] All Jenkins controller-agent remoting configurations validated.")
