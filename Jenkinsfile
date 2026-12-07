// Declarative Multi-Agent Pipeline demonstrating Jenkins Remoting & Node Isolation
pipeline {
  // Built-In Node has 0 executors; top-level 'agent none' forces every stage onto labeled remote agents
  agent none

  options {
    timestamps()
    disableConcurrentBuilds()
    buildDiscarder(logRotator(numToKeepStr: '10'))
  }

  stages {
    stage('Build & Package on Build Agent') {
      agent { label 'linux && build' }
      steps {
        echo "Executing Build Stage on node: ${env.NODE_NAME} (labels: ${env.NODE_LABELS})"
        sh '''
          hostname
          pwd
          python3 --version
          python3 sample-app/build_verifier.py --check
        '''
      }
      post {
        always {
          cleanWs(cleanWhenNotBuilt: false, deleteDirs: true, disableDeferredWipeout: true, notFailBuild: true)
        }
      }
    }

    stage('Automated Tests on Test Agent') {
      agent { label 'linux && test' }
      steps {
        echo "Executing Test Stage on isolated QA node: ${env.NODE_NAME} (labels: ${env.NODE_LABELS})"
        sh '''
          hostname
          pwd
          python3 -m unittest discover -s sample-app -p "test_*.py" -v
        '''
      }
      post {
        always {
          cleanWs(cleanWhenNotBuilt: false, deleteDirs: true, disableDeferredWipeout: true, notFailBuild: true)
        }
      }
    }
  }

  post {
    success {
      echo 'Distributed controller-agent build and test pipeline completed successfully.'
    }
    failure {
      echo 'Distributed pipeline failed. Inspect remote agent logs for details.'
    }
  }
}
