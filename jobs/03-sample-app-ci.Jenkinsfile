// Job 03: Sample Application CI routed strictly to remote agents
pipeline {
  agent none

  stages {
    stage('Checkout & Static Check') {
      agent { label 'build' }
      steps {
        sh 'python3 sample-app/build_verifier.py --check'
      }
    }

    stage('Unit Test Suite') {
      agent { label 'qa' }
      steps {
        sh 'python3 -m unittest discover -s sample-app -p "test_*.py" -v'
      }
    }
  }
}
