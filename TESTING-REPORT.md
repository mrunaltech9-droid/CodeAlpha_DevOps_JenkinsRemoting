# Testing Report — Jenkins Remoting

## Test Environment
- **OS**: Windows 11 (amd64)
- **Python**: 3.14.7
- **Unavailable Infrastructure in Sandbox**: Docker Engine / Docker Compose daemon

## Executed Checks & Actual Results
1. **Remoting Configuration & JCasC Validator (`py scripts/validate-remoting.py`)**
   - Status: **PASSED** (Exit Code `0`)
   - Verified presence of all 12 core project files (`docker-compose.yml`, `Jenkinsfile`, `casc/jenkins.yaml`, `controller/Dockerfile`, `agents/Dockerfile.agent`, `jobs/*.Jenkinsfile`, `sample-app/*`).
   - Verified `docker-compose.yml` defines `jenkins-controller`, `agent-build`, `agent-test`, `JENKINS_WEB_SOCKET`, and `jenkins-remoting-net`.
   - Verified `casc/jenkins.yaml` enforces `numExecutors: 0`, `remotingSecurity`, `agent-linux-build`, `agent-linux-test`, and `webSocket: true`.
   - Verified `Jenkinsfile` enforces `agent none` and distinct label routing (`linux && build`, `linux && test`).
2. **Sample Workload Execution (`py sample-app/build_verifier.py --node local-sim-agent --role build --check`)**
   - Status: **PASSED** (Exit Code `0`, valid JSON report + `[PASS] Remote agent environment verification succeeded.`)
3. **Sample Workload Unit Tests (`py -m unittest discover -s sample-app -p "test_*.py" -v`)**
   - Status: **PASSED** (`3/3` tests passed in `0.148s`, `OK`)

## Not Executed (External Infrastructure Required)
- `docker compose up -d`: Could not run in this environment because Docker Desktop / Docker Engine is not installed. Live Jenkins UI and JNLP/WebSocket container handshake must be verified on a Docker-enabled host.

## Recorded Evidence
- `../Evidence/02-DevOps_JenkinsRemoting/validation-and-sample-tests.txt`
