# Installation Guide — Jenkins Remoting

## Prerequisites
- Docker Engine `>= 24.0` and Docker Compose v2 (`docker compose`)
- Python `>= 3.10` (for local validation scripts and sample app)
- At least 4 GB RAM available for Jenkins JVM + 2 agent containers

## Step 1: Prepare Environment Variables
```bash
cd 02-DevOps_JenkinsRemoting
./scripts/setup-env.sh
# Or on Windows PowerShell:
# .\scripts\setup-env.ps1
```
This creates a gitignored `.env` file with a randomized `JENKINS_ADMIN_PASSWORD`.

## Step 2: Start the Jenkins Controller
```bash
docker compose up -d --build jenkins-controller
docker compose logs -f jenkins-controller
```
Wait until `Jenkins is fully up and running` appears, then open `http://localhost:8080` and sign in with `admin` and the password from `.env`.

## Step 3: Retrieve Agent Connection Secrets & Connect Remote Agents
1. In Jenkins UI, navigate to **Manage Jenkins > Nodes**.
2. Click `agent-linux-build` and copy its `-secret <token>` value into `JENKINS_AGENT_BUILD_SECRET` inside `.env`.
3. Click `agent-linux-test` and copy its `-secret <token>` value into `JENKINS_AGENT_TEST_SECRET` inside `.env`.
4. Launch both remote agents:
   ```bash
   docker compose up -d --build agent-build agent-test
   ```
5. Refresh **Manage Jenkins > Nodes** to confirm both remote agents show as **Online**.
