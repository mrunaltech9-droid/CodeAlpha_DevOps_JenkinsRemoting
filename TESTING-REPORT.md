# Testing Report — Jenkins Remoting

## Test Environment
- **OS**: Windows 11 (amd64)
- **Python**: 3.14.7

## 1. Successfully Tested (Locally Verified)
- **`py scripts/validate-remoting.py`** — **PASSED** (Exit Code `0`): Verified all 12 core files, `docker-compose.yml` services/network/WebSocket flags, `casc/jenkins.yaml` security & node isolation (`numExecutors: 0`, `remotingSecurity:`, `webSocket: true`, `agent-linux-build`, `agent-linux-test`), and `Jenkinsfile` label routing (`agent none`, `linux && build`, `linux && test`).
- **`py sample-app/build_verifier.py --node local-sim-agent --role build --check`** — **PASSED** (Exit Code `0`): Emitted valid JSON node report and `[PASS] Remote agent environment verification succeeded.`
- **`py -m unittest discover -s sample-app -p "test_*.py" -v`** — **PASSED** (`3/3` tests passed, `OK`).

## 2. Implemented But Untested Locally
- Building `controller/Dockerfile` and `agents/Dockerfile.agent`.
- Starting `jenkins-controller`, `agent-build`, and `agent-test` via `docker compose up -d`.
- Live Jenkins controller–agent WebSocket handshake and running `Jenkinsfile` / `jobs/*.Jenkinsfile` on remote agents.

## 3. Blocked By External Requirements
- **Docker Desktop / Docker Engine & Docker Compose**: Not installed on this machine (`docker` / `docker-compose` not found).
- **Jenkins Runtime**: Requires Docker containers or a live Jenkins controller + agents.

## Recorded Evidence
- `../Evidence/02-DevOps_JenkinsRemoting/validation-and-sample-tests.txt`
