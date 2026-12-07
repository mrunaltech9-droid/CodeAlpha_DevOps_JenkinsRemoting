# Testing Report — Jenkins Remoting

## Test Environment
- **OS**: Windows 11 (amd64)
- **Python**: 3.14.7

## 1. Successfully Tested (Locally Verified)
- **`py scripts/validate-remoting.py`** — **PASSED** (Exit Code `0`): Verified all 12 core files, `docker-compose.yml` services/network/WebSocket flags/port `8080:8080`, `controller/plugins.txt` (7 installed plugins), `casc/jenkins.yaml` security & node isolation (`numExecutors: 0`, `mode: EXCLUSIVE`, `securityRealm`, `authorizationStrategy`, `remotingSecurity: enabled: true`, `webSocket: true`, `agent-linux-build`, `agent-linux-test`), absence of unsupported `security.sSHD`, and `Jenkinsfile` label routing (`agent none`, `linux && build`, `linux && test`).
- **`py -m unittest discover -s sample-app -p "test_*.py" -v`** — **PASSED** (`3/3` tests passed, `OK`).

## 2. Implemented But Untested Locally
- Building `controller/Dockerfile` and `agents/Dockerfile.agent`.
- Starting `jenkins-controller`, `agent-build`, and `agent-test` via `docker compose up -d` after removing `security.sSHD` from `casc/jenkins.yaml`.
- Live Jenkins controller–agent WebSocket handshake and running `Jenkinsfile` / `jobs/*.Jenkinsfile` on remote agents.

## 3. Blocked By External Requirements
- **Docker Named Pipe Access in Sandbox**: Although Docker Desktop `29.10.1` is installed on the host, the sandbox blocks connecting to `npipe:////./pipe/docker_engine` (`permission denied`), so live `docker compose` verification must be executed directly in the user's PowerShell terminal.

## Recorded Evidence
- `../Evidence/02-DevOps_JenkinsRemoting/validation-and-sample-tests.txt`
