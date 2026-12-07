# Demonstration Script — Jenkins Remoting

## 1. Architecture & Node Isolation (1 minute)
- Open `docker-compose.yml` and `casc/jenkins.yaml`.
- Explain why `numExecutors: 0` is set on the controller: builds must never execute on the controller itself.
- Highlight the two isolated agent containers (`agent-build` and `agent-test`) on `jenkins-remoting-net`.

## 2. Security Practices (1 minute)
- Show `.env.example` (no hardcoded secrets committed).
- Point out `remotingSecurity.enabled: true`, `allowAnonymousRead: false`, non-root `jenkins` user in `agents/Dockerfile.agent`, and WebSocket transport.

## 3. Live Validation & Sample Workload (1 minute)
```bash
python3 scripts/validate-remoting.py
python3 -m unittest discover -s sample-app -p "test_*.py" -v
```

## 4. Docker Compose & Pipeline Run (2 minutes, on Docker host)
- Run `docker compose up -d` and show **Manage Jenkins > Nodes** with both agents online.
- Trigger `Jenkinsfile` and `jobs/02-distributed-parallel-pipeline.Jenkinsfile`.
- Show Console Output proving `Build` executed on `agent-linux-build` and `Test` executed on `agent-linux-test`.
