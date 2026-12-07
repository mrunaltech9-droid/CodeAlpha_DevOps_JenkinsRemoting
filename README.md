# Distributed Jenkins Controller–Agent Remoting

A containerized **Jenkins Controller + Dual Remote Agent** architecture built with Docker Compose, Jenkins Configuration as Code (JCasC), WebSocket inbound remoting, and label-based declarative pipelines (`Jenkinsfile` + `jobs/`).

## Key Features
- **Node Isolation Enforced**: Controller Built-In Node configured with `numExecutors: 0` (`EXCLUSIVE`), ensuring all build/test workloads run strictly on remote agents.
- **Role-Separated Remote Agents**:
  - `agent-linux-build` (labels: `linux build java python`)
  - `agent-linux-test` (labels: `linux test qa python`)
- **Secure Remoting Practices**:
  - WebSocket inbound transport (`webSocket: true`) over isolated Docker bridge network `jenkins-remoting-net`
  - Agent-to-Controller security subsystem enabled (`remotingSecurity.enabled: true`)
  - Non-root `jenkins` user inside agent containers
  - Zero hardcoded secrets (`.env.example` + environment variable injection)
- **Sample Pipelines & Runnable Workload**:
  - Main `Jenkinsfile` (sequential multi-agent routing)
  - `jobs/01-agent-label-routing.Jenkinsfile`
  - `jobs/02-distributed-parallel-pipeline.Jenkinsfile`
  - `jobs/03-sample-app-ci.Jenkinsfile`
  - `sample-app/build_verifier.py` + `sample-app/test_build_verifier.py`

## Folder Structure
```text
02-DevOps_JenkinsRemoting/
├── docker-compose.yml
├── Jenkinsfile
├── .env.example
├── .gitignore
├── controller/
│   ├── Dockerfile
│   └── plugins.txt
├── agents/
│   └── Dockerfile.agent
├── casc/
│   └── jenkins.yaml
├── jobs/
│   ├── 01-agent-label-routing.Jenkinsfile
│   ├── 02-distributed-parallel-pipeline.Jenkinsfile
│   └── 03-sample-app-ci.Jenkinsfile
├── sample-app/
│   ├── build_verifier.py
│   ├── sample_app_helper.py
│   └── test_build_verifier.py
└── scripts/
    ├── setup-env.ps1
    ├── setup-env.sh
    └── validate-remoting.py
```

## Quick Validation
```bash
python3 scripts/validate-remoting.py
python3 -m unittest discover -s sample-app -p "test_*.py" -v
```
