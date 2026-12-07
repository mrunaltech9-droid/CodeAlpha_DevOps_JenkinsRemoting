// Job 01: Demonstrates routing stages to distinct agents by label
pipeline {
  agent none

  stages {
    stage('Verify Build Agent Isolation') {
      agent { label 'build' }
      steps {
        sh '''
          echo "Running on Build Agent: $NODE_NAME"
          echo "Workspace path: $WORKSPACE"
          id
          uname -a
        '''
      }
    }

    stage('Verify QA Test Agent Isolation') {
      agent { label 'test' }
      steps {
        sh '''
          echo "Running on Test Agent: $NODE_NAME"
          echo "Workspace path: $WORKSPACE"
          id
          uname -a
        '''
      }
    }
  }
}
