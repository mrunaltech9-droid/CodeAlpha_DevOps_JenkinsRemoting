# Troubleshooting Guide — Jenkins Remoting

| Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| Agent container exits with `401 Unauthorized` or `Invalid secret` | `JENKINS_AGENT_*_SECRET` in `.env` does not match the controller node secret | Copy exact secret from **Manage Jenkins > Nodes > `<node>`** into `.env` and recreate the agent container: `docker compose up -d --force-recreate agent-build`. |
| Build stays stuck in queue: `Waiting for next available executor` | Pipeline requests a label not present on any online agent (or requests `built-in` where `numExecutors: 0`) | Check node labels in `casc/jenkins.yaml` (`linux build java python` / `linux test qa python`) and align `agent { label '...' }` in `Jenkinsfile`. |
| WebSocket agent fails to connect | Controller still booting or proxy strips `Upgrade: websocket` headers | Verify controller health (`docker compose ps`), check `docker compose logs agent-build`, and configure reverse proxy WebSocket passthrough if applicable. |
| `Permission denied` inside `/home/jenkins/agent` | Volume permissions owned by `root` instead of UID `1000` (`jenkins`) | Run `docker compose down -v` and rebuild using `agents/Dockerfile.agent`, which runs `chown -R jenkins:jenkins /home/jenkins/agent`. |
| Plugin installation fails during image build | Transient network or outdated plugin coordinate in `plugins.txt` | Re-run `docker compose build --no-cache jenkins-controller` and inspect `jenkins-plugin-cli` output. |
