// Job 02: Demonstrates parallel distributed execution across multiple remote agents
pipeline {
  agent none

  stages {
    stage('Parallel Distributed Verification') {
      parallel {
        stage('Build Node Diagnostics') {
          agent { label 'linux && build' }
          steps {
            sh '''
              echo "[Build Agent] Node=$NODE_NAME Host=$(hostname)"
              python3 sample-app/build_verifier.py --node "$NODE_NAME" --role build
            '''
          }
        }

        stage('Test Node Diagnostics') {
          agent { label 'linux && test' }
          steps {
            sh '''
              echo "[Test Agent] Node=$NODE_NAME Host=$(hostname)"
              python3 sample-app/build_verifier.py --node "$NODE_NAME" --role test
            '''
          }
        }
      }
    }
  }
}
