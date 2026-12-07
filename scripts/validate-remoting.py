"""Validates Jenkins Remoting Docker Compose, JCasC config, plugins, and Jenkinsfiles."""

from pathlib import Path
import re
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
for expected in ("jenkins-controller", "agent-build", "agent-test", "JENKINS_WEB_SOCKET", "jenkins-remoting-net", '"8080:8080"'):
    if expected not in compose_text:
        errors.append(f"docker-compose.yml missing '{expected}'")
    else:
        print(f"[OK]   docker-compose.yml contains '{expected}'")

plugins_raw = (ROOT / "controller/plugins.txt").read_text(encoding="utf-8")
installed_plugins = {
    line.strip().split(":")[0]
    for line in plugins_raw.splitlines()
    if line.strip() and not line.strip().startswith("#")
}
print(f"[OK]   Installed controller plugins ({len(installed_plugins)}): {', '.join(sorted(installed_plugins))}")

casc_text = (ROOT / "casc/jenkins.yaml").read_text(encoding="utf-8")
for idx, raw_line in enumerate(casc_text.splitlines(), start=1):
    if "\t" in raw_line:
        errors.append(f"casc/jenkins.yaml line {idx} contains tab indentation (invalid YAML)")

for expected in (
    "numExecutors: 0",
    "mode: EXCLUSIVE",
    "securityRealm:",
    "authorizationStrategy:",
    "remotingSecurity:",
    "enabled: true",
    "agent-linux-build",
    "agent-linux-test",
    "webSocket: true",
):
    if expected not in casc_text:
        errors.append(f"casc/jenkins.yaml missing '{expected}'")
    else:
        print(f"[OK]   casc/jenkins.yaml enforces '{expected}'")

if re.search(r"^\s*sSHD\s*:", casc_text, re.MULTILINE) and "sshd" not in installed_plugins:
    errors.append("casc/jenkins.yaml defines 'sSHD', which requires the 'sshd' plugin in controller/plugins.txt")
else:
    print("[OK]   casc/jenkins.yaml contains no unsupported sSHD element for installed plugins")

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
