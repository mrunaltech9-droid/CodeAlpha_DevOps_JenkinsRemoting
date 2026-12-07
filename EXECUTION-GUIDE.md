# Execution Guide — Jenkins Remoting

## 1. Local Configuration & Sample App Verification (No Docker Required)
```bash
python3 scripts/validate-remoting.py
python3 sample-app/build_verifier.py --node local-sim-agent --role build --check
python3 -m unittest discover -s sample-app -p "test_*.py" -v
```

## 2. Running Distributed Pipelines in Jenkins
Once `jenkins-controller`, `agent-build`, and `agent-test` are online:
1. Create a **Pipeline** job in Jenkins UI (e.g., `distributed-main-pipeline`).
2. Under **Pipeline > Definition**, choose **Pipeline script from SCM** (or paste the contents of `Jenkinsfile` / `jobs/*.Jenkinsfile` directly for quick testing).
3. Click **Build Now** and inspect **Console Output**.

## 3. Verifying Agent Assignment & Isolation
- Inspect console output to confirm:
  - Stage `Build & Package on Build Agent` prints `Running on agent-linux-build`.
  - Stage `Automated Tests on Test Agent` prints `Running on agent-linux-test`.
  - Attempting to schedule a job with `agent { label 'built-in' }` remains queued indefinitely because `numExecutors: 0` enforces node isolation.
- Run `jobs/02-distributed-parallel-pipeline.Jenkinsfile` to observe both remote agents executing concurrently.

## Expected Output
- `validate-remoting.py` prints `[PASS] All Jenkins controller-agent remoting configurations validated.`
- `unittest` prints `Ran 3 tests ... OK`.
- Jenkins console logs show distinct container hostnames for `agent-linux-build` and `agent-linux-test`.
