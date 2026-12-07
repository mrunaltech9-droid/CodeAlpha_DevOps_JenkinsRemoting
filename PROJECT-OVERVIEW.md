# Project Overview — Jenkins Remoting

## Objective
Architect and document a secure, reproducible Jenkins distributed build topology where a central controller schedules jobs across isolated, label-targeted remote agents using Docker Compose and Jenkins Configuration as Code (JCasC).

## Problem Being Solved
Running builds directly on the Jenkins controller exposes controller credentials, degrades UI responsiveness, and causes tool-version conflicts across projects. Moving execution to isolated remote agents solves resource contention, improves security boundaries, and enables parallel scaling.

## Node Isolation Architecture
1. **Controller Isolation (`numExecutors: 0`)**: Configured in `casc/jenkins.yaml` so no pipeline can accidentally execute on the controller node.
2. **Label-Driven Scheduling**: Top-level `agent none` in every `Jenkinsfile` forces each stage to declare explicit labels (`linux && build` vs `linux && test`).
3. **Filesystem & Process Isolation**: Each remote agent runs in its own container with its own mounted workspace volume (`agent_build_workdir`, `agent_test_workdir`) under the unprivileged `jenkins` account.
4. **Remoting Security**: `remotingSecurity.enabled: true` blocks unauthorized agent-to-controller file/command access, and anonymous reads are disabled.

## Secure Agent Connection Practices
- **WebSocket Transport**: Inbound agents connect over authenticated WebSocket (`JENKINS_WEB_SOCKET=true`), avoiding arbitrary outbound TCP port requirements across firewalls.
- **Externalized Secrets**: Passwords and JNLP agent secrets are supplied via `.env` (gitignored) rather than baked into Docker images or `jenkins.yaml`.
- **Least Privilege**: Agents do not mount `/var/run/docker.sock` unless explicitly required, preventing container-escape privilege escalation.

## Future Improvements
- Terminate TLS at an Nginx/Traefik reverse proxy in front of `jenkins-controller` (`https://`) for encrypted WebSocket (`wss://`) in production.
- Add ephemeral dynamic agents using the Docker or Kubernetes cloud plugin.
